from app.tasks import celery_app
import asyncio


@celery_app.task(bind=True)
def analyze_video_task(self, video_id: int):
    """异步分析视频"""
    from app.services.analyzer import VideoAnalyzer
    from app.core.database import async_session
    from app.models.analysis import Analysis
    from app.models.video import Video
    from sqlalchemy import select

    async def _analyze():
        analyzer = VideoAnalyzer()

        async with async_session() as db:
            result = await db.execute(select(Video).where(Video.id == video_id))
            video = result.scalar_one_or_none()
            if not video:
                return {"error": "视频不存在"}

            analysis_result = await analyzer.analyze_by_url(video.video_url)

            analysis = Analysis(
                video_id=video_id,
                visual_data=analysis_result.get("visual"),
                text_data=analysis_result.get("text"),
                audio_data=analysis_result.get("audio"),
                extra_data=analysis_result.get("metadata"),
            )
            db.add(analysis)
            await db.commit()

            return {"status": "completed", "analysis_id": analysis.id}

    return asyncio.run(_analyze())
