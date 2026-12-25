"""cli 模块的测试。"""

import sys

from web_info_extractor import cli
from web_info_extractor.extractor import ExtractResult, WebInfoError


def test_main_without_args_prints_usage(capsys):
    assert cli.main([]) == 2
    assert "用法" in capsys.readouterr().out


def test_main_reads_sys_argv_when_argv_is_none(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["web-info-extractor"])
    assert cli.main() == 2
    assert "用法" in capsys.readouterr().out


def test_main_prints_result(monkeypatch, capsys):
    def fake_extract(self, url: str) -> ExtractResult:
        return ExtractResult(title="T", links=["https://a.test/", "https://b.test/"])

    monkeypatch.setattr(cli.WebInfoExtractor, "extract", fake_extract)

    assert cli.main(["https://example.com/"]) == 0

    out = capsys.readouterr().out
    assert "Title: T" in out
    assert "Links: 2" in out
    assert "- https://a.test/" in out
    assert "- https://b.test/" in out


def test_main_reports_error(monkeypatch, capsys):
    def boom(self, url: str) -> ExtractResult:
        raise WebInfoError("failed")

    monkeypatch.setattr(cli.WebInfoExtractor, "extract", boom)

    assert cli.main(["https://example.com/"]) == 1
    assert "错误" in capsys.readouterr().out
