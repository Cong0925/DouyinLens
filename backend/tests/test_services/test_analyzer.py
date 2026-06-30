import pytest
from app.services.analyzer import VideoAnalyzer


def test_analyzer_init():
    """测试分析器初始化"""
    analyzer = VideoAnalyzer(provider="openai")
    assert analyzer.provider == "openai"


def test_analyzer_provider():
    """测试不同提供商"""
    openai_analyzer = VideoAnalyzer(provider="openai")
    anthropic_analyzer = VideoAnalyzer(provider="anthropic")
    assert openai_analyzer.provider == "openai"
    assert anthropic_analyzer.provider == "anthropic"
