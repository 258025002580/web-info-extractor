# web-info-extractor

一个用于提取网页标题与超链接的 Python 小工具，作为《开源软件开发与技术》课程 Assignment3 的项目仓库。

## 功能

- 输入一个网页 URL，输出页面标题
- 提取页面中的 `http` / `https` 链接，把相对地址转换为绝对地址
- 按首次出现顺序去重，并输出去重后的链接数量
- 无标题时输出空标题，无有效链接时输出 0 条，请求失败时给出明确错误提示

## 环境要求

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)

## 安装

```bash
git clone https://github.com/258025002580/web-info-extractor.git
cd web-info-extractor
uv sync
```

## 运行

```bash
uv run web-info-extractor https://example.com
```

输出示例：

```text
Title: Example Domain
Links: 0
```

当页面包含链接时，会在链接数量之后逐行列出：

```text
Title: Example Page
Links: 2
- https://example.com/docs
- https://example.com/about
```

## 开发与测试

运行测试并查看覆盖率：

```bash
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

代码质量检查：

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files
```

## 项目结构

```text
src/web_info_extractor/
├── __init__.py     # 包导出
├── parser.py       # HTML 解析
├── extractor.py    # 网页获取与信息提取
└── cli.py          # 命令行入口
tests/              # pytest 测试
```

## 协作说明

AI 辅助开发的规则见 [AGENTS.md](./AGENTS.md)。
