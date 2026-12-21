
FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:0.13.15 /uv /uvx /bin/

WORKDIR /app

ENV UV_PYTHON_DOWNLOADS=0

COPY pyproject.toml uv.lock README.md ./
COPY src/ ./src/
COPY tests/ ./tests/

RUN uv sync --locked --dev --python 3.14

CMD ["uv", "run", "--no-sync", "pytest", "-q"]
