import json
import os
from typing import List, Dict, Optional
from datetime import datetime

class FileManager:
    def __init__(self):
        self.band_file = "data/band_info.json"
        self.song_file = "data/song_data.json"
        self._ensure_data_files()
        self._initialize_sample_data()
    
    def _ensure_data_files(self):
        """确保数据文件存在，如果不存在则创建空文件"""
        os.makedirs("data", exist_ok=True)
        
        if not os.path.exists(self.band_file):
            with open(self.band_file, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
        
        if not os.path.exists(self.song_file):
            with open(self.song_file, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
    
    def _initialize_sample_data(self):
        """初始化示例数据"""
        bands = self._read_bands()
        if not bands:
            # 添加示例乐队数据
            sample_bands = [
                {
                    "id": 1,
                    "name": "MyGO!!!!!",
                    "description": "迷失自我，但却向前。她们以充满情感的摇滚乐，表达年轻人的迷茫与坚定。",
                    "created_at": datetime.now().isoformat()
                },
                {
                    "id": 2,
                    "name": "Ave Mujica",
                    "description": "虚伪的假面，真实的自我。这是一个神秘且充满戏剧性的交响乐团，每个成员都带着面具。",
                    "created_at": datetime.now().isoformat()
                },
                {
                    "id": 3,
                    "name": "Poppin'Party",
                    "description": "充满活力的流行摇滚乐队，用音乐传递快乐和正能量。",
                    "created_at": datetime.now().isoformat()
                },
                {
                    "id": 4,
                    "name": "Roselia",
                    "description": "追求完美音乐表现的实力派乐队，以华丽的哥特式风格著称。",
                    "created_at": datetime.now().isoformat()
                },
                {
                    "id": 5,
                    "name": "Afterglow",
                    "description": "青梅竹马组成的硬摇滚乐队，音乐风格强烈而直接。",
                    "created_at": datetime.now().isoformat()
                }
            ]
            self._write_bands(sample_bands)
    
    def _read_bands(self) -> List[Dict]:
        """读取乐队数据"""
        try:
            with open(self.band_file, 'r', encoding='utf-8') as f:
                bands = json.load(f)
                if not isinstance(bands, list):
                    return []
                return bands
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _write_bands(self, bands: List[Dict]):
        """写入乐队数据"""
        with open(self.band_file, 'w', encoding='utf-8') as f:
            json.dump(bands, f, ensure_ascii=False, indent=2)

    
    def _read_songs(self) -> List[Dict]:
        """读取歌曲数据"""
        try:
            with open(self.song_file, 'r', encoding='utf-8') as f:
                songs = json.load(f)
                if not isinstance(songs, list):
                    return []
                return songs
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _write_songs(self, songs: List[Dict]):
        """写入歌曲数据"""
        with open(self.song_file, 'w', encoding='utf-8') as f:
            json.dump(songs, f, ensure_ascii=False, indent=2)
    
    def _generate_band_id(self) -> int:
        """生成乐队ID"""
        bands = self._read_bands()
        if not bands:
            return 1
        return max(band.get('id', 0) for band in bands) + 1
    
    def _generate_song_id(self) -> int:
        """生成歌曲ID"""
        songs = self._read_songs()
        if not songs:
            return 1
        return max(song.get('id', 0) for song in songs) + 1
    
    # 乐队相关操作
    def get_all_bands(self) -> List[Dict]:
        """获取所有乐队"""
        return self._read_bands()
    
    def get_band_by_name(self, name: str) -> Optional[Dict]:
        """根据名称获取乐队"""
        bands = self._read_bands()
        for band in bands:
            if band.get('name') == name:
                return band
        return None
    
    def get_band_by_id(self, band_id: int) -> Optional[Dict]:
        """根据ID获取乐队"""
        bands = self._read_bands()
        for band in bands:
            if band.get('id') == band_id:
                return band
        return None
    
    def create_band(self, band_data: Dict) -> Dict:
        """创建新乐队"""
        bands = self._read_bands()
        
        # 检查乐队名称是否已存在
        if any(band.get('name') == band_data.get('name') for band in bands):
            raise ValueError("乐队名称已存在")
        
        # 生成新ID和时间戳
        band_data['id'] = self._generate_band_id()
        band_data['created_at'] = datetime.now().isoformat()
        
        bands.append(band_data)
        self._write_bands(bands)
        return band_data
    
    # 歌曲相关操作
    def get_all_songs(self) -> List[Dict]:
        """获取所有歌曲"""
        return self._read_songs()
    
    def get_song_by_id(self, song_id: int) -> Optional[Dict]:
        """根据ID获取歌曲"""
        songs = self._read_songs()
        for song in songs:
            if song.get('id') == song_id:
                return song
        return None
    
    def get_songs_by_band(self, band_name: str) -> List[Dict]:
        """根据乐队获取歌曲"""
        songs = self._read_songs()
        return [song for song in songs if song.get("band") == band_name]
    
    def search_songs_by_title(self, title: str) -> List[Dict]:
        """根据标题搜索歌曲"""
        songs = self._read_songs()
        title_lower = title.lower()
        return [song for song in songs if title_lower in song.get("title", "").lower()]
    
    def create_song(self, song_data: Dict) -> Dict:
        """创建新歌曲"""
        # 验证乐队是否存在
        band = self.get_band_by_name(song_data.get("band"))
        if not band:
            raise ValueError("所属乐队不存在")
        songs = self._read_songs()
        if any(song.get("title") == song_data.get("title") for song in songs):
            raise ValueError("歌曲名称已存在")
        # 生成新ID和时间戳
        song_data["id"] = self._generate_song_id()
        song_data["created_at"] = datetime.now().isoformat()
        song_data["updated_at"] = song_data["created_at"]

        songs.append(song_data)
        self._write_songs(songs)
        return song_data
    
    def update_song(self, song_id: int, song_data: Dict) -> Optional[Dict]:
        """更新歌曲"""
        songs = self._read_songs()
        for song in songs:
            if song.get("id") == song_id:
                # 验证乐队是否存在
                band_name = song_data.get("band")
                if band_name:
                    bands = self._read_bands()
                    if not any(band.get("name") == band_name for band in bands):
                        return None 
                # 更新字段
                for key in ["title", "author", "lyrics", "band"]:
                    if key in song_data:
                        song[key] = song_data[key]
                # 修改更新时间
                song["updated_at"] = datetime.now().isoformat()
    
                self._write_songs(songs)
                return song
        return None
    
    def delete_song(self, song_id: int) -> bool:
        """删除歌曲"""
        songs = self._read_songs()
        new_songs = [song for song in songs if song.get("id") != song_id]
        if len(new_songs) == len(songs):
            return False
        self._write_songs(new_songs)
        return True