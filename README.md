# Job Feed Starter
Tiny Python job feed application with search and API.

## Installation
```bash
pip install -r requirements.txt
```

## Running the API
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
