import re
import httpx
from typing import Optional, Dict, Any
from app.core.config import get_settings

settings = get_settings()


class DouyinCrawler:
    """抖音视频爬虫服务"""

    DOUYIN_SHARE_PATTERN = r"https?://v\.douyin\.com/[A-Za-z0-9]+"
    DOUYIN_VIDEO_PATTERN = r"https?://www\.douyin\.com/video/(\d+)"
    DOUYIN_AUTHOR_PATTERN = r"https?://www\.douyin\.com/user/([A-Za-z0-9]+)"

    def __init__(self, proxy: Optional[str] = None):
        self.proxy = proxy or settings.PROXY_URL
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

    async def parse_url(self, url: str) -> Dict[str, Any]:
        """解析抖音链接，返回视频或作者信息"""
        if re.match(self.DOUYIN_SHARE_PATTERN, url):
            return await self._resolve_share_url(url)
        elif re.match(self.DOUYIN_VIDEO_PATTERN, url):
            video_id = re.match(self.DOUYIN_VIDEO_PATTERN, url).group(1)
            return {"type": "video", "video_id": video_id}
        elif re.match(self.DOUYIN_AUTHOR_PATTERN, url):
            author_id = re.match(self.DOUYIN_AUTHOR_PATTERN, url).group(1)
            return {"type": "author", "author_id": author_id}
        else:
            raise ValueError(f"无法识别的链接: {url}")

    async def _resolve_share_url(self, share_url: str) -> Dict[str, Any]:
        """解析短链接获取真实URL"""
        async with httpx.AsyncClient(proxy=self.proxy) as client:
            response = await client.get(share_url, headers=self.headers, follow_redirects=True)
            final_url = str(response.url)

            if "/video/" in final_url:
                video_id = re.search(r"/video/(\d+)", final_url).group(1)
                return {"type": "video", "video_id": video_id}
            elif "/user/" in final_url:
                author_id = re.search(r"/user/([A-Za-z0-9]+)", final_url).group(1)
                return {"type": "author", "author_id": author_id}

            raise ValueError(f"无法解析链接: {final_url}")

    async def get_video_info(self, video_id: str) -> Dict[str, Any]:
        """获取视频详细信息"""
        import yt_dlp

        url = f"https://www.douyin.com/video/{video_id}"
        ydl_opts = {
            "quiet": True,
            "no_warnings": True,
            "proxy": self.proxy,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                "douyin_id": video_id,
                "title": info.get("title"),
                "description": info.get("description"),
                "duration": info.get("duration"),
                "cover_url": info.get("thumbnail"),
                "video_url": info.get("url"),
                "like_count": info.get("like_count", 0),
                "comment_count": info.get("comment_count", 0),
            }

    async def get_author_videos(self, author_id: str) -> list[Dict[str, Any]]:
        """获取作者的所有视频（简化实现）"""
        # 完整实现需要处理分页和反爬
        return []
