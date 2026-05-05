import pytest

@pytest.mark.anyio
async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200

@pytest.mark.anyio
async def test_get_orderbook(client):
    resp = await client.get("/api/v1/orderbook/AAPL?depth=5")
    assert resp.status_code == 200
    assert resp.json()["symbol"] == "AAPL"

@pytest.mark.anyio
async def test_get_metrics(client):
    resp = await client.get("/api/v1/analytics/AAPL/metrics")
    assert resp.status_code == 200
