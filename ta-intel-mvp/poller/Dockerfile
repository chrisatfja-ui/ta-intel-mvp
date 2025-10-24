FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir feedparser psycopg2-binary requests
CMD ["python", "poller.py"]
