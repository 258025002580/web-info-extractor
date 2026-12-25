# AGENTS.md

本文件是 `web-info-extractor` 的项目级 Coding Agent 指令，供 AI 辅助开发与后续维护时遵循。当前版本对应项目已实现的功能、测试与质量检查配置。

## 1. 项目目标与主要功能

`web-info-extractor` 是一个 Python 命令行工具：输入一个网页 URL，输出该页面的标题和有效超链接列表。

主要功能：

1. 使用 `requests` 获取网页 HTML，请求设置 10 秒超时（可配置）。
2. 使用 `beautifulsoup4` 解析 HTML：
   - 提取 `<title>` 文本，缺少标题时返回空字符串；
   - 提取 `<a href>`，相对链接基于页面 URL 转换为绝对链接；
   - 只保留 `http` / `https` 协议链接；
   - 按首次出现顺序去重，并返回去重后的数量。
3. 页面没有有效链接时返回空列表；网络或 HTTP 错误统一抛出 `WebInfoError`。
4. 提供命令行入口：`uv run web-info-extractor <url>`。

## 2. 开发工具

- Python 3.13，依赖与环境使用 `uv` 管理（`pyproject.toml` + `uv.lock`）。
- 测试：`pytest`、`pytest-cov`（开发依赖，位于 `[dependency-groups].dev`）。
- 代码质量：`Ruff`（Lint 与格式化）、`pre-commit`。
- 版本控制：Git，远程仓库位于 GitHub。

## 3. 实际项目结构

```text
web-info-extractor/
├── src/web_info_extractor/
│   ├── __init__.py     # 包导出：main、WebInfoExtractor、ExtractResult、WebInfoError、parse_html
│   ├── parser.py       # parse_html：纯解析函数，不发起网络请求
│   ├── extractor.py    # WebInfoExtractor.fetch / extract，封装 requests 与异常
│   └── cli.py          # main：命令行参数处理与输出格式
├── tests/
│   ├── test_parser.py
│   ├── test_extractor.py
│   └── test_cli.py
├── pyproject.toml
├── uv.lock
└── .pre-commit-config.yaml
```

职责边界：

- `parser.py` 只做 HTML 解析，输入字符串，输出标题与链接，便于独立测试。
- `extractor.py` 负责网络获取，并把 `requests.RequestException` 转换为 `WebInfoError`。
- `cli.py` 只负责参数与输出，不包含解析逻辑。

## 4. 编码规范

- 遵循 PEP 8，行宽 88，由 `ruff format` 统一格式。
- 函数、方法与属性使用类型注解；公共接口写简短 docstring。
- 异常信息需包含出错 URL，便于定位。
- 核心业务代码控制在 100 行左右，不写与功能无关的代码。
- 不提交虚拟环境、缓存、覆盖率数据与构建产物。

## 5. 测试与覆盖率

运行测试并查看覆盖率：

```bash
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

要求：

- 语句覆盖率必须保持 **100%**，分支覆盖率不低于 **50%**。
- 测试不得访问真实网站，`requests.get` 必须使用 Fake 或 Mock 替换。
- 测试需覆盖：正常页面、缺少标题、无有效链接、相对链接、重复链接、请求异常与 HTTP 错误。
- 不得使用 `# pragma: no cover`、排除配置等方式人为提高覆盖率。

## 6. 代码质量检查

```bash
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files
```

- Ruff 配置位于 `pyproject.toml` 的 `[tool.ruff]` 与 `[tool.ruff.lint]`，`select = ["E4", "E7", "E9", "F"]`。
- pre-commit 使用本地钩子调用 `uv run ruff`，版本由 `uv.lock` 锁定，避免额外下载。
- 提交前必须保证上述三条命令全部通过。

## 7. 对 Coding Agent 的要求

1. 修改代码前先用一句话说明打算做什么，涉及多文件时先列出改动清单。
2. 只改与当前任务相关的文件，不重构无关代码，不随意新增依赖。
3. 每次改动后必须运行第 5、6 节中的测试、覆盖率与质量检查命令，并在回复中给出结果。
4. 新增功能需同步补充测试，保持语句覆盖率 100%。
5. 不得通过删除测试、放宽断言、修改覆盖率或 Ruff 配置等方式让检查"通过"。
6. 生成的代码需由我逐段检查后再提交；提交信息应准确概括修改内容。
