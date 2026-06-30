from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.prompt import Prompt
from app.models.analysis import Analysis
from app.schemas.prompt import PromptResponse, PromptGenerateRequest
from app.services.prompt_generator import PromptGenerator

router = APIRouter(prefix="/api/prompts", tags=["prompts"])


@router.post("/generate", response_model=PromptResponse)
async def generate_prompt(
    data: PromptGenerateRequest,
    db: AsyncSession = Depends(get_db),
):
    """基于分析结果生成提示词"""
    result = await db.execute(select(Analysis).where(Analysis.video_id == data.video_id))
    analysis = result.scalar_one_or_none()
    if not analysis:
        raise HTTPException(status_code=404, detail="请先分析视频")

    generator = PromptGenerator()
    prompts = await generator.generate(
        analysis=analysis.visual_data or {},
        style=data.style,
    )

    prompt = Prompt(
        analysis_id=analysis.id,
        kling_prompt=prompts["kling_prompt"],
        negative_prompt=prompts.get("negative_prompt"),
        style_preset=data.style,
    )
    db.add(prompt)
    await db.commit()
    await db.refresh(prompt)
    return prompt


@router.get("", response_model=list[PromptResponse])
async def list_prompts(db: AsyncSession = Depends(get_db)):
    """获取提示词列表"""
    result = await db.execute(select(Prompt))
    return result.scalars().all()


@router.put("/{prompt_id}", response_model=PromptResponse)
async def update_prompt(
    prompt_id: int,
    kling_prompt: str,
    db: AsyncSession = Depends(get_db),
):
    """更新提示词"""
    result = await db.execute(select(Prompt).where(Prompt.id == prompt_id))
    prompt = result.scalar_one_or_none()
    if not prompt:
        raise HTTPException(status_code=404, detail="提示词不存在")

    prompt.kling_prompt = kling_prompt
    prompt.version += 1
    await db.commit()
    await db.refresh(prompt)
    return prompt


@router.delete("/{prompt_id}")
async def delete_prompt(prompt_id: int, db: AsyncSession = Depends(get_db)):
    """删除提示词"""
    result = await db.execute(select(Prompt).where(Prompt.id == prompt_id))
    prompt = result.scalar_one_or_none()
    if not prompt:
        raise HTTPException(status_code=404, detail="提示词不存在")

    await db.delete(prompt)
    await db.commit()
    return {"status": "deleted"}
