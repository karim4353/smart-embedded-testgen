#!/bin/bash
set -e
echo "Seeding data..."
python3 tools/seed_data.py
echo "Done. To run the API:"
echo "export FLASK_APP=backend/app.py"
echo "flask run --port 8000"
