from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.video import Video
from app.models.author import Author
from app.schemas.video import VideoCreate, VideoResponse
from app.services.crawler import DouyinCrawler

router = APIRouter(prefix="/api/videos", tags=["videos"])


@router.post("", response_model=VideoResponse)
async def add_video_from_url(url: str, db: AsyncSession = Depends(get_db)):
    """通过链接添加视频"""
    crawler = DouyinCrawler()
    parsed = await crawler.parse_url(url)

    if parsed["type"] != "video":
        raise HTTPException(status_code=400, detail="链接不是视频")

    result = await db.execute(select(Video).where(Video.douyin_id == parsed["video_id"]))
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    video_info = await crawler.get_video_info(parsed["video_id"])

    # 获取或创建默认作者
    result = await db.execute(select(Author).limit(1))
    author = result.scalar_one_or_none()
    if not author:
        author = Author(platform_uid="default", nickname="默认作者")
        db.add(author)
        await db.flush()

    video = Video(
        douyin_id=parsed["video_id"],
        video_url=video_info.get("video_url", ""),
        cover_url=video_info.get("cover_url"),
        title=video_info.get("title"),
        description=video_info.get("description"),
        duration=video_info.get("duration"),
        author_id=author.id,
        like_count=video_info.get("like_count", 0),
        comment_count=video_info.get("comment_count", 0),
    )
    db.add(video)
    await db.commit()
    await db.refresh(video)
    return video


@router.get("/{author_id}", response_model=list[VideoResponse])
async def list_author_videos(author_id: int, db: AsyncSession = Depends(get_db)):
    """获取作者的视频列表"""
    result = await db.execute(select(Video).where(Video.author_id == author_id))
    return result.scalars().all()
