#!/bin/sh
set -e

echo "Waiting for PostgreSQL (${POSTGRES_HOST}:${POSTGRES_PORT})..."
until python -c "
import os, socket, sys
host = os.environ.get('POSTGRES_HOST', 'postgres')
port = int(os.environ.get('POSTGRES_PORT', '5432'))
s = socket.socket()
try:
    s.settimeout(2)
    s.connect((host, port))
    s.close()
    sys.exit(0)
except Exception:
    sys.exit(1)
"; do
  sleep 2
done

echo "Waiting for MySQL (${MYSQL_HOST}:${MYSQL_PORT})..."
until python -c "
import os, socket, sys
host = os.environ.get('MYSQL_HOST', 'mysql')
port = int(os.environ.get('MYSQL_PORT', '3306'))
s = socket.socket()
try:
    s.settimeout(2)
    s.connect((host, port))
    s.close()
    sys.exit(0)
except Exception:
    sys.exit(1)
"; do
  sleep 2
done

# Коротка пауза, щоб MySQL повністю прийняв auth
sleep 3

echo "Running migrations (PostgreSQL default — основна БД)..."
python manage.py migrate --database=default --noinput

echo "Running migrations (MySQL — лише app extra)..."
python manage.py migrate extra --database=mysql --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

if [ "${SEED_DEMO_DATA:-0}" = "1" ]; then
  python manage.py seed_demo || true
fi

echo "Starting: $*"
exec "$@"
