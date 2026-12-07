# Job Feed Starter
Tiny Python job feed application with search and API.

## Live Deployment
API URL: [https://beep-engineering-backend.onrender.com/jobs](https://beep-engineering-backend.onrender.com/jobs)
Swagger Docs: [https://beep-engineering-backend.onrender.com/docs](https://beep-engineering-backend.onrender.com/docs)

## Installation
```bash
pip install -r requirements.txt
```

## Running the API Locally
```bash
python main.py
```
Swagger UI available at `http://localhost:8000/docs`.

## Testing
```bash
pytest
```

## API Endpoints
- `GET /jobs`: List jobs
- `GET /jobs?city=Pune&q=analyst&fresher_only=true`
