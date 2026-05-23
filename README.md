## Database

MySQL is automatically initialized on startup using `init-db.sql`.

**Table**: `ai_analysis_log`

| Column | Description |
|---|---|
| `id` | Primary key |
| `image_path` | Path of the image file |
| `success` | Whether the API call succeeded |
| `message` | Response message |
| `class` | Classification result (on success) |
| `confidence` | Confidence score (on success) |
| `request_timestamp` | Time the request was sent |
| `response_timestamp` | Time the response was received |

## Troubleshooting

### Port conflict

If ports 3000, 8000, or 8001 are already in use, update the 
port settings in `docker-compose.yml`.

### MySQL connection error

MySQL may take a moment to finish starting up. Check the logs:

```bash
docker-compose logs mysql
```

### Cannot access from browser

Check the CORS settings. Make sure the frontend URL is included 
in `allow_origins` in `backend/app/main.py`.

## Local Development

To run without Docker Compose:

### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ENVIRONMENT=development uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

### Mock API

```bash
cd mock-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8001 --reload
```
