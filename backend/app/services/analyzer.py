import json
from typing import Dict, Any, Optional
from openai import AsyncOpenAI
from anthropic import AsyncAnthropic
from app.core.config import get_settings

settings = get_settings()


class VideoAnalyzer:
    """视频内容分析服务"""

    def __init__(self, provider: str = "openai"):
        self.provider = provider
        if provider == "openai":
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        elif provider == "anthropic":
            self.client = AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)

    async def analyze_by_url(self, video_url: str) -> Dict[str, Any]:
        """通过URL分析视频内容"""
        if self.provider == "openai":
            return await self._analyze_openai(video_url)
        else:
            return await self._analyze_anthropic(video_url)

    async def _analyze_openai(self, video_url: str) -> Dict[str, Any]:
        """使用 OpenAI Vision 分析"""
        response = await self.client.chat.completions.create(
            model="gpt-4-vision-preview",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """分析这个视频，返回JSON格式：
{
  "visual": {
    "scenes": ["场景列表"],
    "objects": ["物体列表"],
    "style": "视觉风格描述"
  },
  "text": {
    "ocr": "视频中的文字",
    "subtitle": "字幕内容"
  },
  "audio": {
    "bgm_type": "背景音乐类型",
    "speech_speed": "语速"
  },
  "metadata": {
    "duration": 时长秒数,
    "aspect_ratio": "画面比例"
  }
}"""
                        },
                        {
                            "type": "video_url",
                            "video_url": {"url": video_url},
                        },
                    ],
                }
            ],
            max_tokens=1000,
        )
        content = response.choices[0].message.content
        # 尝试解析 JSON
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return {
                "visual": {"scenes": [], "objects": [], "style": ""},
                "text": {"ocr": content, "subtitle": ""},
                "audio": {"bgm_type": "", "speech_speed": ""},
                "metadata": {"duration": 0, "aspect_ratio": ""},
            }

    async def _analyze_anthropic(self, video_url: str) -> Dict[str, Any]:
        """使用 Claude Vision 分析"""
        # Anthropic 的视频支持有限，返回基础分析
        return {
            "visual": {"scenes": [], "objects": [], "style": ""},
            "text": {"ocr": "", "subtitle": ""},
            "audio": {"bgm_type": "", "speech_speed": ""},
            "metadata": {"duration": 0, "aspect_ratio": ""},
        }

    async def generate_script(self, analysis: Dict[str, Any], style: str = "default") -> str:
        """根据分析结果生成视频脚本"""
        prompt = f"""基于以下视频分析结果，生成一个详细的视频制作脚本：

分析结果：
{json.dumps(analysis, ensure_ascii=False, indent=2)}

要求：
1. 包含分镜脚本（时间、画面、口播文案）
2. 包含拍摄建议
3. 包含音乐推荐
4. 包含标题和话题标签建议

风格：{style}
"""
        response = await self.client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
        )
        return response.choices[0].message.content
