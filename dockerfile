FROM python:3.10
WORKDIR /app

COPY pyproject.toml .
COPY uv.lock .

RUN pip install uv
RUN apt-get update && apt-get install -y httpie && rm -rf /var/lib/apt/lists/*
RUN uv sync --frozen

COPY . .

CMD ["uv", "run", "main.py"]
