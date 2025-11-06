from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from models.bangdream_models import (
    BandResponse, SongCreate, SongResponse, SongUpdate, PaginatedResponse
)
from services.db_manager import DatabaseManager

router = APIRouter(prefix="/api", tags=["bands"])
db_manager = DatabaseManager()

@router.get("/bands", response_model=List[BandResponse])
def get_bands(name: Optional[str] = Query(None)):
    """获取所有乐队或按名称查询特定乐队"""
    if name:
        band = db_manager.get_band_by_name(name)
        if not band:
            raise HTTPException(status_code=404, detail="乐队不存在")
        return [band]
    return db_manager.get_all_bands()

@router.get("/songs", response_model=PaginatedResponse)
def get_songs(
    band: Optional[str] = Query(None),
    title: Optional[str] = Query(None),
    page_index: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100)
):
    """获取歌曲列表（支持分页和过滤）"""
    songs, total = db_manager.get_songs(band, title, page_index, page_size)
    return {"songs": songs, "total": total, "page_index": page_index, "page_size": page_size}

@router.get("/songs/{song_id}", response_model=SongResponse)
def get_song(song_id: int):
    """根据ID获取歌曲详情"""
    song = db_manager.get_song_by_id(song_id)
    if not song:
        raise HTTPException(status_code=404, detail="歌曲不存在")
    return song

@router.post("/songs", response_model=SongResponse, status_code=201)
def create_song(song: SongCreate):
    """创建新歌曲"""
    band = db_manager.get_band_by_name(song.band)
    if not band:
        raise HTTPException(status_code=404, detail="乐队不存在")
    song_id = db_manager.create_song(song.model_dump())
    return db_manager.get_song_by_id(song_id)

@router.put("/songs/{song_id}", response_model=SongResponse)
def update_song(song_id: int, song: SongUpdate):
    """更新歌曲信息"""
    existing_song = db_manager.get_song_by_id(song_id)
    if not existing_song:
        raise HTTPException(status_code=404, detail="歌曲不存在")
    if song.band:
        band = db_manager.get_band_by_name(song.band)
        if not band:
            raise HTTPException(status_code=404, detail="乐队不存在")
    success = db_manager.update_song(song_id, song.model_dump())
    if not success:
        raise HTTPException(status_code=404, detail="更新失败，歌曲不存在")
    return db_manager.get_song_by_id(song_id)


@router.delete("/songs/{song_id}", status_code=204)
def delete_song(song_id: int):
    """删除歌曲"""
    success = db_manager.delete_song(song_id)
    if not success:
        raise HTTPException(status_code=404, detail="删除失败，歌曲不存在")
    
@router.get("/songs/async", response_model=PaginatedResponse)
async def async_get_songs(
    band: Optional[str] = Query(None),
    title: Optional[str] = Query(None),
    page_index: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100)
):
    """异步获取歌曲列表（支持分页和过滤）"""
    songs, total = await db_manager.get_songs(band, title, page_index, page_size)
    return {"songs": songs, "total": total, "page_index": page_index, "page_size": page_size}