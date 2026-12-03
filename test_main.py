from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_region_cities() -> None:
    """Return the dataset's cities for a case-sensitive region name."""
    response = client.get("/regions/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_region_not_found() -> None:
    """Return the specified 404 response for an unknown region."""
    response = client.get("/regions/spain")
    assert response.status_code == 404
    assert response.json() == {"detail": "Region not found"}


def test_monthly_average() -> None:
    """Preserve the existing monthly weather response."""
    response = client.get("/countries/Spain/Seville/January")
    assert response.status_code == 200
    assert response.json() == {"high": 61, "low": 41}