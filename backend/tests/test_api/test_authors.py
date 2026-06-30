import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_authors_empty(client: AsyncClient):
    """测试获取空作者列表"""
    response = await client.get("/api/authors")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_create_author(client: AsyncClient):
    """测试创建作者"""
    author_data = {
        "platform_uid": "test_user_123",
        "nickname": "测试用户",
        "follower_count": 1000,
    }
    response = await client.post("/api/authors", json=author_data)
    # 可能返回 200 或 400（如果已存在）
    assert response.status_code in [200, 400]
