import pytest
from app.services.crawler import DouyinCrawler


def test_parse_video_url():
    """测试解析视频链接"""
    crawler = DouyinCrawler()
    result = crawler.parse_url.__wrapped__()  # 同步测试
    # 测试 URL 匹配模式
    import re
    assert re.match(DouyinCrawler.DOUYIN_VIDEO_PATTERN, "https://www.douyin.com/video/123456")


def test_parse_share_url_pattern():
    """测试分享链接模式匹配"""
    import re
    assert re.match(DouyinCrawler.DOUYIN_SHARE_PATTERN, "https://v.douyin.com/abc123")
    assert re.match(DouyinCrawler.DOUYIN_SHARE_PATTERN, "http://v.douyin.com/xyz789")


def test_parse_invalid_url():
    """测试无效链接"""
    import re
    assert not re.match(DouyinCrawler.DOUYIN_VIDEO_PATTERN, "https://invalid-url.com")
