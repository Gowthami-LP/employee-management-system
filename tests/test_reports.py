def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_summary_empty_database(client):
    response = client.get("/reports/summary")
    assert response.status_code == 200
    assert response.json()["total_employees"] == 0
