from fastapi import APIRouter, HTTPException, Query, Path
from typing import Optional, List
from services.file_manager import FileManager
from models.bangdream_models import (
    BandResponse, SongCreate, SongResponse, SongUpdate, PaginatedResponse
)

router = APIRouter(prefix="/api", tags=["文件存储版本"])
file_manager = FileManager()

@router.get("/bands", response_model=List[BandResponse])
def get_bands(name: Optional[str] = Query(None, description="乐队名称")):
    """获取乐队列表或根据名称查询特定乐队"""
    if name:
        band = file_manager.get_band_by_name(name)
        if not band:
            raise HTTPException(status_code=404, detail="乐队不存在")
        return [band]
    return file_manager.get_all_bands()

@router.get("/songs", response_model=PaginatedResponse)
def get_songs(
    band: Optional[str] = Query(None, description="乐队名称"),
    title: Optional[str] = Query(None, description="歌曲名称（模糊搜索）"),
    page_index: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页数量")
):
    """获取歌曲列表，支持按乐队、标题搜索和分页"""
    all_songs = file_manager._read_songs()

    filtered_songs = all_songs
    if band:
        filtered_songs = [song for song in filtered_songs if song.get("band") == band]
    if title:
        filtered_songs = [song for song in filtered_songs if title.lower() in song.get("title", "").lower()]

    total = len(filtered_songs)

    start = (page_index - 1) * page_size
    end = start + page_size
    paginated_songs = filtered_songs[start:end]

    return {
        "songs": paginated_songs,
        "total": total,
        "page_index": page_index,
        "page_size": page_size
    }

@router.get("/songs/{song_id}", response_model=SongResponse)
def get_song_detail(song_id: int = Path(..., ge=1, description="歌曲ID")):
    """根据ID获取歌曲详情"""
    song = file_manager.get_song_by_id(song_id)
    if not song:
        raise HTTPException(status_code=404, detail="歌曲不存在")
    return song

@router.post("/songs", response_model=SongResponse, status_code=201)
def create_song(song: SongCreate):
    """创建新歌曲"""
    try:
        return file_manager.create_song(song.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/songs/{song_id}", response_model=SongResponse)
def update_song(song_id: int = Path(..., ge=1, description="歌曲ID"), song: SongUpdate = None):
    """更新歌曲信息"""
    try:
        updated = file_manager.update_song(song_id, song.model_dump(exclude_unset=True))
        if not updated:
            raise HTTPException(status_code=404, detail="歌曲不存在")
        return updated
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/songs/{song_id}", status_code=204)
def delete_song(song_id: int = Path(..., ge=1, description="歌曲ID")):
    """删除歌曲"""
    success = file_manager.delete_song(song_id)
    if not success:
        raise HTTPException(status_code=404, detail="歌曲不存在")
    

    