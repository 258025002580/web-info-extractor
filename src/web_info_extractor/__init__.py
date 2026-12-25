"""网页信息提取工具：输出页面标题与去重后的绝对链接。"""

from .cli import main
from .extractor import ExtractResult, WebInfoError, WebInfoExtractor
from .parser import parse_html

__all__ = [
    "ExtractResult",
    "WebInfoError",
    "WebInfoExtractor",
    "main",
    "parse_html",
]
