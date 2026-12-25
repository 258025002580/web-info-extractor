"""extractor 模块的测试，网络请求全部使用 Fake 替代。"""

import pytest
import requests

from web_info_extractor.extractor import ExtractResult, WebInfoError, WebInfoExtractor


class FakeResponse:
    """模拟 requests.Response 的最小实现。"""

    def __init__(self, text: str, error: Exception | None = None) -> None:
        self.text = text
        self._error = error

    def raise_for_status(self) -> None:
        if self._error is not None:
            raise self._error


def test_extract_returns_title_and_deduplicated_links(monkeypatch):
    html = (
        "<html><head><title>Hi</title></head>"
        "<body><a href='/a'>A</a><a href='/a'>A again</a></body></html>"
    )
    monkeypatch.setattr(requests, "get", lambda url, timeout: FakeResponse(html))

    result = WebInfoExtractor().extract("https://example.com/")

    assert isinstance(result, ExtractResult)
    assert result.title == "Hi"
    assert result.links == ["https://example.com/a"]
    assert result.link_count == 1


def test_fetch_passes_url_and_timeout(monkeypatch):
    captured: dict[str, object] = {}

    def fake_get(url: str, timeout: float) -> FakeResponse:
        captured["url"] = url
        captured["timeout"] = timeout
        return FakeResponse("<html></html>")

    monkeypatch.setattr(requests, "get", fake_get)

    WebInfoExtractor(timeout=7).fetch("https://example.com/")

    assert captured == {"url": "https://example.com/", "timeout": 7}


def test_fetch_wraps_connection_error(monkeypatch):
    def fake_get(url: str, timeout: float) -> FakeResponse:
        raise requests.ConnectionError("boom")

    monkeypatch.setattr(requests, "get", fake_get)

    with pytest.raises(WebInfoError) as excinfo:
        WebInfoExtractor().fetch("https://example.com/")

    assert "https://example.com/" in str(excinfo.value)


def test_fetch_wraps_http_error(monkeypatch):
    monkeypatch.setattr(
        requests,
        "get",
        lambda url, timeout: FakeResponse("", requests.HTTPError("404")),
    )

    with pytest.raises(WebInfoError):
        WebInfoExtractor().fetch("https://example.com/")
