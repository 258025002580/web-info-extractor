"""命令行入口。"""

import sys

from .extractor import WebInfoError, WebInfoExtractor


def main(argv: list[str] | None = None) -> int:
    """运行命令行程序，返回进程退出码。"""
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("用法：web-info-extractor <url>")
        return 2

    try:
        result = WebInfoExtractor().extract(args[0])
    except WebInfoError as exc:
        print(f"错误：{exc}")
        return 1

    print(f"Title: {result.title}")
    print(f"Links: {result.link_count}")
    for link in result.links:
        print(f"- {link}")
    return 0
