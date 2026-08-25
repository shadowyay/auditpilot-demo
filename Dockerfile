FROM python:3.12.8-slim@sha256:034724ef64585eeb0e82385e9aabcbe1b4a1fe3d9f23b6a2e18b8f52e1a3b7c9

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

RUN useradd --create-home --uid 10001 appuser
USER appuser

CMD ["python", "app.py"]
