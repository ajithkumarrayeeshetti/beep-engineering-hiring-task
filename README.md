# Job Feed API

Backend hiring assessment project providing a REST API for job filtering.

## API Endpoints
- `GET /jobs`: Returns job list (default: freshers only, newest first).
- Parameters: `city` (string), `q` (role substring), `fresher_only` (boolean).

## Local Development
1. Install dependencies: `pip install -r requirements.txt`
2. Run server: `python main.py`
3. Swagger Docs: `http://localhost:8000/docs`

## Testing
`pytest`

## Deployment
Live API: https://beep-engineering-backend.onrender.com/jobs
