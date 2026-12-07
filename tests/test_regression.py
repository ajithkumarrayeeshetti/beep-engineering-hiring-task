from jobfeed.feed import load, search
import json
from fastapi.testclient import TestClient
from main import app

# Test date sorting

def test_date_sorting_newest_first():
    jobs = load()
    results = search(jobs)

    # Check if results are sorted by posted_on in descending order
    for i in range(len(results) - 1):
        assert results[i]['posted_on'] >= results[i + 1]['posted_on']

# Test HTTP API endpoint

client = TestClient(app)

def test_api_endpoint():
    # Test default endpoint
    response = client.get("/jobs")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

    # Check if results are sorted by posted_on in descending order
    for i in range(len(data) - 1):
        assert data[i]['posted_on'] >= data[i + 1]['posted_on']

    # Test with city filter
    response = client.get("/jobs?city=Pune")
    assert response.status_code == 200
    data = response.json()
    assert all(job['city'] == 'Pune' for job in data)

    # Check if results are sorted by posted_on in descending order
    for i in range(len(data) - 1):
        assert data[i]['posted_on'] >= data[i + 1]['posted_on']

    # Test with role filter
    response = client.get("/jobs?q=Analyst")
    assert response.status_code == 200
    data = response.json()
    assert all('analyst' in job['title'].lower() for job in data)

    # Check if results are sorted by posted_on in descending order
    for i in range(len(data) - 1):
        assert data[i]['posted_on'] >= data[i + 1]['posted_on']