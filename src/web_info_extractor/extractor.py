"""网页获取与信息提取。"""

from dataclasses import dataclass

import requests

from .parser import parse_html

DEFAULT_TIMEOUT = 10.0


class WebInfoError(Exception):
    """网页获取失败时抛出的异常。"""


@dataclass(frozen=True)
class ExtractResult:
    """一次网页信息提取的结果。"""

    title: str
    links: list[str]

    @property
    def link_count(self) -> int:
        """去重后的链接数量。"""
        return len(self.links)


class WebInfoExtractor:
    """获取网页并提取标题与链接。"""

    def __init__(self, timeout: float = DEFAULT_TIMEOUT) -> None:
        self.timeout = timeout

    def fetch(self, url: str) -> str:
        """获取网页 HTML，失败时抛出 WebInfoError。"""
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise WebInfoError(f"无法获取网页：{url}") from exc
        return response.text

    def extract(self, url: str) -> ExtractResult:
        """获取网页并返回标题与去重后的绝对链接。"""
        html = self.fetch(url)
        title, links = parse_html(html, base_url=url)
        return ExtractResult(title=title, links=links)
