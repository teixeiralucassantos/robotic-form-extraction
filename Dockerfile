FROM python:3.12-slim

WORKDIR /app
COPY src ./src
COPY pyproject.toml .

ENV PYTHONPATH=/app/src

ENTRYPOINT ["python", "-m", "form_extraction.cli"]
