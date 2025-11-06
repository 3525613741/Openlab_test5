import sqlite3
import os
import aiosqlite
from typing import List, Optional, Tuple, Dict, Any
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path: str = "data/band.db"):
        self.db_path = db_path
        self.init_database()

    def get_connection(self):
        """获取数据库连接"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # 使查询结果可以像字典一样访问
        return conn

    def init_database(self):
        """初始化数据库表结构"""
        # 确保数据目录存在
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            
            # 创建乐队表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS bands (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    description TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 创建歌曲表
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS songs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT,
                    lyrics TEXT,
                    band TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # 插入初始乐队数据
            initial_bands = [
                ("MyGO!!!!!", "迷失自我，但却向前。她们以充满情感的摇滚乐，表达年轻人的迷茫与坚定。"),
                ("Ave Mujica", "虚伪的假面，真实的自我。这是一个神秘且充满戏剧性的交响乐团，每个成员都带着面具。"),
                ("Morfonica", "如梦似幻的交响乐团。她们以小提琴为主轴，演奏出优雅而华丽的乐章。")
            ]
            
            cursor.executemany(
                "INSERT OR IGNORE INTO bands (name, description) VALUES (?, ?)",
                initial_bands
            )
            # 检查歌曲表是否为空
            cursor.execute("SELECT COUNT(*) as count FROM songs")
            song_count = cursor.fetchone()["count"]

            if song_count == 0:
            # 插入一些示例歌曲数据
                initial_songs = [
                    ("黑色生日", "Doloris", "歌词内容...", "Ave Mujica"),
                    ("迷星叫", "MyGO!!!!!", "歌词内容...", "MyGO!!!!!")
                ]
                
                cursor.executemany(
                    "INSERT OR IGNORE INTO songs (title, author, lyrics, band) VALUES (?, ?, ?, ?)",
                    initial_songs
                )
            
            conn.commit()
        finally:
            conn.close()

    def row_to_dict(self, row) -> Dict[str, Any]:
        """将sqlite3.Row转换为字典"""
        if row is None:
            return None
        return dict(row)

    # 乐队相关操作
    def get_all_bands(self) -> List[Dict[str, Any]]:
        """获取所有乐队"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM bands ORDER BY name")
            rows = cursor.fetchall()
            return [self.row_to_dict(row) for row in rows]
        finally:
            conn.close()

    def get_band_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """根据名称获取乐队"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM bands WHERE name = ?", (name,))
            row = cursor.fetchone()
            return self.row_to_dict(row)
        finally:
            conn.close()

    # 歌曲相关操作
    def get_songs(
        self, 
        band: Optional[str] = None,
        title: Optional[str] = None,
        page_index: int = 1,
        page_size: int = 10
    ) -> Tuple[List[Dict[str, Any]], int]:
        """获取歌曲列表（支持分页和过滤）"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            query = "SELECT * FROM songs WHERE 1=1"
            params = []

            if band:
                query += " AND band = ?"
                params.append(band)
            if title:
                query += " AND title LIKE ?"
                params.append(f"%{title}%")

            count_query = f"SELECT COUNT(*) FROM ({query})"
            cursor.execute(count_query, params)
            total = cursor.fetchone()[0]

            query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
            params.extend([page_size, (page_index - 1) * page_size])
            cursor.execute(query, params)
            rows = cursor.fetchall()

            return [self.row_to_dict(row) for row in rows], total
        finally:
            conn.close()

    def get_song_by_id(self, song_id: int) -> Optional[Dict[str, Any]]:
        """根据ID获取歌曲"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM songs WHERE id = ?", (song_id,))
            row = cursor.fetchone()
            return self.row_to_dict(row)
        finally:
            conn.close()


    def create_song(self, song_data: dict) -> int:
        """创建新歌曲"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO songs (title, author, lyrics, band) VALUES (?, ?, ?, ?)",
                (
                    song_data["title"],
                    song_data.get("author"),
                    song_data.get("lyrics"),
                    song_data["band"],
                ),
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()

    def update_song(self, song_id: int, song_data: dict) -> bool:
        """更新歌曲信息"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE songs SET title = ?, author = ?, lyrics = ?, band = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?
                """,
                (
                    song_data["title"],
                    song_data.get("author"),
                    song_data.get("lyrics"),
                    song_data["band"],
                    song_id,
                ),
            )
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

    def delete_song(self, song_id: int) -> bool:
        """删除歌曲"""
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM songs WHERE id = ?", (song_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
    async def async_get_songs(
        self, 
        band: Optional[str] = None,
        title: Optional[str] = None,
        page_index: int = 1,
        page_size: int = 10
    ) -> Tuple[List[Dict[str, Any]], int]:
        """异步获取歌曲列表"""
        async with aiosqlite.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            query = "SELECT * FROM songs WHERE 1=1"
            params = []

            if band:
                query += " AND band = ?"
                params.append(band)
            if title:
                query += " AND title LIKE ?"
                params.append(f"%{title}%")

            count_query = f"SELECT COUNT(*) FROM ({query})"
            async with conn.execute(count_query, params) as cursor:
                total = (await cursor.fetchone())[0]

            query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
            params.extend([page_size, (page_index - 1) * page_size])
            async with conn.execute(query, params) as cursor:
                rows = await cursor.fetchall()

            return [self.row_to_dict(row) for row in rows], total