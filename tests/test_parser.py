"""parser 模块的测试。"""

from web_info_extractor.parser import parse_html

SAMPLE_HTML = """
<html>
  <head><title>Example Page</title></head>
  <body>
    <a href="/docs">Documentation</a>
    <a href="https://example.com/about">About</a>
    <a href="/docs">Documentation</a>
  </body>
</html>
"""


def test_parse_html_extracts_title_and_absolute_links():
    title, links = parse_html(SAMPLE_HTML, "https://example.com/")

    assert title == "Example Page"
    assert links == ["https://example.com/docs", "https://example.com/about"]


def test_parse_html_without_title_returns_empty_string():
    title, links = parse_html(
        "<html><body><a href='/a'>A</a></body></html>", "https://example.com/"
    )

    assert title == ""
    assert links == ["https://example.com/a"]


def test_parse_html_without_links_returns_empty_list():
    title, links = parse_html("<html><head><title>Only Title</title></head></html>")

    assert title == "Only Title"
    assert links == []


def test_parse_html_skips_empty_and_unsupported_links():
    html = (
        "<html><body>"
        "<a href=''>empty</a>"
        "<a href='mailto:someone@example.com'>mail</a>"
        "<a href='https://example.org/'>ok</a>"
        "</body></html>"
    )

    title, links = parse_html(html, "https://example.com/")

    assert title == ""
    assert links == ["https://example.org/"]


def test_parse_html_keeps_first_occurrence_order():
    html = (
        "<html><body>"
        "<a href='/b'>B</a>"
        "<a href='/a'>A</a>"
        "<a href='/b'>B again</a>"
        "</body></html>"
    )

    _, links = parse_html(html, "https://example.com/")

    assert links == ["https://example.com/b", "https://example.com/a"]
