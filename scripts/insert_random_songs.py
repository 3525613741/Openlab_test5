import sqlite3
import random
from datetime import datetime

DB_PATH = "data/band.db"

def insert_random_songs(n = 100):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    bands = ["MyGO!!!!!", "Ave MUjica", "Morfonica"]

    for i in range(n):
        title = f"测试歌曲_{i}"
        author = random.choice(["Doloris", "Anon", "Shizuku"])
        lyrics = f"测试歌词_{i}..."
        band = random.choice(bands)
        cursor.execute("""
            INSERT INTO songs (title, author, lyrics, band, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)""", (title, author, lyrics, band, datetime.now(), datetime.now()))

    conn.commit()
    conn.close()
    print(f"成功插入{n}条随机歌曲数据")

if __name__ == "__main__":
    insert_random_songs(100)