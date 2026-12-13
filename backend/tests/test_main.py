from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Self-Healing Scraper API"}


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_scrape_invalid_url():
    response = client.post("/api/v1/scrape", json={
        "url": "not-a-valid-url",
        "selector": "h1"
    })
    assert response.status_code == 400
    detail = response.json()["detail"]
    # Either Playwright not installed or invalid URL error
    assert "Invalid URL" in detail or "Playwright is not installed" in detail


def test_scrape_empty_selector():
    response = client.post("/api/v1/scrape", json={
        "url": "https://example.com",
        "selector": ""
    })
    assert response.status_code == 400
    detail = response.json()["detail"]
    # Either Playwright not installed or empty selector error
    assert "Selector cannot be empty" in detail or "Playwright is not installed" in detail
