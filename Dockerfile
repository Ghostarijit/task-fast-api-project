FROM python:3.8-slim

WORKDIR /app

# Install PostgreSQL client for `psql` command
RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x /app/wait-for-db.sh

EXPOSE 8000

CMD ["./wait-for-db.sh"]