"""HTML 解析：从页面源码中提取标题与绝对链接。"""

from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

ALLOWED_SCHEMES = ("http", "https")


def parse_html(html: str, base_url: str = "") -> tuple[str, list[str]]:
    """解析 HTML，返回标题和按首次出现顺序去重后的绝对链接。"""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()
    for anchor in soup.find_all("a", href=True):
        href = str(anchor["href"]).strip()
        if not href:
            continue
        absolute = urljoin(base_url, href)
        if urlparse(absolute).scheme not in ALLOWED_SCHEMES:
            continue
        if absolute in seen:
            continue
        seen.add(absolute)
        links.append(absolute)

    return title, links
