#!/bin/bash
set -e

host="db"

echo "⏳ Waiting for Postgres at $host..."

# Wait until Postgres is ready
until PGPASSWORD=$POSTGRES_PASSWORD psql -h "$host" -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c '\q'; do
  >&2 echo "🕒 Postgres is unavailable - sleeping"
  sleep 2
done

>&2 echo "✅ Postgres is up - running migrations..."

# Run Alembic migrations
alembic upgrade head || {
  echo "❌ Alembic migration failed!"
  exit 1
}

>&2 echo "🚀 Starting FastAPI server..."
uvicorn app.main:app --host 0.0.0.0 --port 8000