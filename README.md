# Image Class Analyzer

A full-stack web application that classifies images via an
external API and stores the results in a database.

## Tech Stack

- **Backend**: FastAPI (Python 3.13)
- **Frontend**: React.js
- **Mock API**: FastAPI
- **Database**: MySQL 8.0
- **Infrastructure**: Docker, Docker Compose

## Setup

### Requirements

- Docker
- Docker Compose

### Installation

1. Clone the repository

```bash
git clone 
cd image-class-analyzer
```

2. Start with Docker Compose

```bash
docker-compose up
```

> Note: The first build may take a few minutes.

### Access

Once running, open the following URLs in your browser:

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- Backend API docs: `http://localhost:8000/docs`
- Mock API: `http://localhost:8001`

## Usage

1. Open `http://localhost:3000` in your browser
2. Enter an image path in the input field
3. Click the Submit button
4. The API response will be displayed on screen

> Note: Only `/image/d03f1d36ca69348c51aa/c413eac329e1c0d03/test.jpg`
> returns a successful result. All other paths return a failure response.

Example response (success):

```
Success: Yes
Message: success
Class: 3
Confidence: 0.8683
```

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
