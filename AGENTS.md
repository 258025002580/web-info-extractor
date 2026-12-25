# AGENTS.md

本文件是 `web-info-extractor` 的项目级 Coding Agent 指令，供 AI 辅助开发时遵循。

## 1. 项目目标与主要功能

`web-info-extractor` 是一个 Python 命令行工具：输入一个网页 URL，输出该页面的标题和有效超链接列表。

主要功能：

1. 使用 `requests` 获取网页 HTML，请求必须设置超时。
2. 使用 `beautifulsoup4` 解析 HTML：
   - 提取 `<title>` 文本，缺少标题时返回空字符串；
   - 提取 `<a href>`，相对链接用页面 URL 转换为绝对链接；
   - 只保留 `http` / `https` 协议链接；
   - 按首次出现顺序去重，返回去重后的数量。
3. 页面没有有效链接时正常返回空列表；请求失败时抛出明确的异常。
4. 提供可直接运行的命令行入口。

## 2. 开发工具

- Python 3.13，依赖与环境使用 `uv` 管理（`pyproject.toml` + `uv.lock`）。
- 测试：`pytest`、`pytest-cov`。
- 代码质量：`Ruff`（Lint 与格式化）、`pre-commit`。
- 版本控制：Git，远程仓库位于 GitHub。

## 3. 代码组织与编码规范

目录结构：

```text
src/web_info_extractor/
├── __init__.py     # 包导出
├── parser.py       # HTML 解析，纯函数，不涉及网络
├── extractor.py    # 网页获取与信息提取的类
└── __main__.py     # 命令行入口
tests/              # pytest 测试
```

约定：

- 解析逻辑与网络请求分离，解析函数不直接发起请求，便于测试。
- 遵循 PEP 8，行宽 88。
- 函数与类使用类型注解，公共接口写简短 docstring。
- 网络异常统一转换为项目自定义的 `WebInfoError`。
- 核心业务代码控制在 100 行左右，不写与功能无关的代码。
- 不提交虚拟环境、缓存和构建产物。

## 4. 对 Coding Agent 的要求

1. 修改代码前先用一句话说明打算做什么，涉及多文件时先列出改动清单。
2. 只改与当前任务相关的文件，不重构无关代码，不随意新增依赖。
3. 新增或修改功能后，必须运行 `uv run ruff check .`、`uv run ruff format --check .` 和 `uv run pytest`，并在回复中给出结果。
4. 不得通过删除测试、放宽断言、修改覆盖率配置等方式让检查"通过"。
5. 生成的代码需由我逐段检查后再提交；提交信息应准确概括修改内容。
6. 测试不得依赖真实网站，网络请求需使用 Mock 或 Fake。
