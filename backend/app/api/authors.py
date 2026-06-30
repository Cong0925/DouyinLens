from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorResponse
from app.services.crawler import DouyinCrawler

router = APIRouter(prefix="/api/authors", tags=["authors"])


@router.post("", response_model=AuthorResponse)
async def create_author(data: AuthorCreate, db: AsyncSession = Depends(get_db)):
    """添加作者"""
    result = await db.execute(select(Author).where(Author.platform_uid == data.platform_uid))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="作者已存在")

    author = Author(**data.model_dump())
    db.add(author)
    await db.commit()
    await db.refresh(author)
    return author


@router.post("/from-url", response_model=AuthorResponse)
async def add_author_from_url(url: str, db: AsyncSession = Depends(get_db)):
    """通过抖音链接添加作者"""
    crawler = DouyinCrawler()
    parsed = await crawler.parse_url(url)

    if parsed["type"] != "author":
        raise HTTPException(status_code=400, detail="链接不是作者主页")

    result = await db.execute(select(Author).where(Author.platform_uid == parsed["author_id"]))
    existing = result.scalar_one_or_none()
    if existing:
        return existing

    author = Author(
        platform_uid=parsed["author_id"],
        nickname=f"user_{parsed['author_id'][:8]}",
    )
    db.add(author)
    await db.commit()
    await db.refresh(author)
    return author


@router.get("", response_model=list[AuthorResponse])
async def list_authors(db: AsyncSession = Depends(get_db)):
    """获取作者列表"""
    result = await db.execute(select(Author))
    return result.scalars().all()
