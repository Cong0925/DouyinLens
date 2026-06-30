import json
from typing import Dict, Any, Optional
from openai import AsyncOpenAI
from app.core.config import get_settings

settings = get_settings()


class PromptGenerator:
    """视频生成提示词生成器"""

    STYLE_TEMPLATES = {
        "default": "自然真实风格",
        "cinematic": "电影级质感",
        "warm": "温暖治愈风格",
        "dynamic": "动感快节奏",
        "elegant": "优雅精致风格",
    }

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

    async def generate(
        self,
        analysis: Dict[str, Any],
        style: str = "default",
        duration: int = 15,
    ) -> Dict[str, str]:
        """根据分析结果生成可灵提示词"""
        style_desc = self.STYLE_TEMPLATES.get(style, style)

        prompt = f"""基于以下视频分析结果，生成用于可灵AI视频生成的提示词。

视频分析：
- 场景：{analysis.get('visual', {}).get('scenes', [])}
- 物体：{analysis.get('visual', {}).get('objects', [])}
- 风格：{analysis.get('visual', {}).get('style', '')}
- 文案：{analysis.get('text', {}).get('subtitle', '')}
- 音乐类型：{analysis.get('audio', {}).get('bgm_type', '')}

要求：
1. 生成正向提示词（kling_prompt），描述要生成的视频内容
2. 生成负向提示词（negative_prompt），描述要避免的内容
3. 提示词时长：{duration}秒
4. 视频风格：{style_desc}

输出格式（JSON）：
{{
  "kling_prompt": "正向提示词",
  "negative_prompt": "负向提示词"
}}
"""
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
        )

        content = response.choices[0].message.content
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return {
                "kling_prompt": content,
                "negative_prompt": "模糊、低质量、变形",
            }

    async def generate_script(
        self,
        analysis: Dict[str, Any],
        duration: int = 30,
    ) -> str:
        """生成人工制作脚本"""
        prompt = f"""基于以下视频分析结果，生成一个完整的视频制作脚本。

视频分析：
{json.dumps(analysis, ensure_ascii=False, indent=2)}

要求：
1. 时长：{duration}秒
2. 包含完整的分镜脚本表格
3. 包含拍摄建议
4. 包含音乐推荐
5. 包含标题和话题标签建议

请用 Markdown 格式输出。
"""
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
        )
        return response.choices[0].message.content
