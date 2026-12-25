FROM python:3.13-slim

# 使用与本地一致的 uv 版本，避免依赖解析差异
COPY --from=ghcr.io/astral-sh/uv:0.11.28 /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=0

WORKDIR /app

# 先复制依赖清单与锁文件，利用镜像层缓存
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project

# 复制项目源码与测试代码，再安装项目本身
COPY . .
RUN uv sync --locked

# 容器默认启动即运行全部测试
CMD ["uv", "run", "--no-sync", "pytest", "-q"]
