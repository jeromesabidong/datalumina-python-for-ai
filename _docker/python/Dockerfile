ARG PYTHON_VERSION
FROM python:${PYTHON_VERSION}-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH=/opt/venv/bin:$PATH

# A virtual environment that can be kept in a volume
RUN python -m venv /opt/venv

WORKDIR /app

CMD ["python", "main.py"]
