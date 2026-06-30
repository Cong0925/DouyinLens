import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_videos_empty(client: AsyncClient):
    """测试获取空视频列表"""
    response = await client.get("/api/videos/1")
    # 可能返回 200（空列表）或 404
    assert response.status_code in [200, 404]
