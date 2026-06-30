from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.video import Video
from app.models.analysis import Analysis
from app.schemas.analysis import AnalysisResponse

router = APIRouter(prefix="/api", tags=["analysis"])


@router.post("/videos/{video_id}/analyze", response_model=dict)
async def trigger_analysis(video_id: int, db: AsyncSession = Depends(get_db)):
    """触发视频分析"""
    result = await db.execute(select(Video).where(Video.id == video_id))
    video = result.scalar_one_or_none()
    if not video:
        raise HTTPException(status_code=404, detail="视频不存在")

    # 注意：Celery 任务需要 Redis 运行，这里简化为同步处理
    # 在生产环境中应使用: task = analyze_video_task.delay(video_id)
    from app.services.analyzer import VideoAnalyzer
    analyzer = VideoAnalyzer()
    import asyncio
    analysis_result = asyncio.run(analyzer.analyze_by_url(video.video_url))

    analysis = Analysis(
        video_id=video_id,
        visual_data=analysis_result.get("visual"),
        text_data=analysis_result.get("text"),
        audio_data=analysis_result.get("audio"),
        metadata=analysis_result.get("metadata"),
    )
    db.add(analysis)
    await db.commit()
    await db.refresh(analysis)

    return {"analysis_id": analysis.id, "status": "completed"}


@router.get("/analyses/{analysis_id}", response_model=AnalysisResponse)
async def get_analysis(analysis_id: int, db: AsyncSession = Depends(get_db)):
    """获取分析结果"""
    result = await db.execute(select(Analysis).where(Analysis.id == analysis_id))
    analysis = result.scalar_one_or_none()
    if not analysis:
        raise HTTPException(status_code=404, detail="分析不存在")
    return analysis


@router.get("/videos/{video_id}/analysis", response_model=AnalysisResponse)
async def get_video_analysis(video_id: int, db: AsyncSession = Depends(get_db)):
    """获取视频的分析结果"""
    result = await db.execute(select(Analysis).where(Analysis.video_id == video_id))
    analysis = result.scalar_one_or_none()
    if not analysis:
        raise HTTPException(status_code=404, detail="未找到分析结果")
    return analysis
