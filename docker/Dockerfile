FROM python:3.11-slim

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:0.6.14 /uv /uvx /bin/

COPY pyproject.toml .python-version ./
COPY config ./config
COPY docs ./docs
COPY domains ./domains
COPY dialogues ./dialogues
COPY pptx ./pptx
COPY tests ./tests
COPY README.md ./

RUN uv sync --no-cache

CMD ["uv", "run", "pytest"]
