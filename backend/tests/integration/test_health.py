def test_health_check(client):
    """Verifies that the system health check route is online and validating dependencies."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    
    data = response.json()
    assert "status" in data
    assert data["api"] == "healthy"
    assert "database" in data
    assert data["status"] in ["healthy", "degraded"]
