#!/bin/sh

# Wait for DB to be ready
echo "Waiting for database..."
sleep 5  # or use pg_isready

# Initialize DB
echo "Initializing DB..."
python init_db.py

# Start app
echo "Starting app..."
exec flask run --host=0.0.0.0 --port=5000
