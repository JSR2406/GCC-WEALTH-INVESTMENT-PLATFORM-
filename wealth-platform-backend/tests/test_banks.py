"""Contract tests for public, read-only sample endpoints."""
import pytest

@pytest.mark.parametrize("path", ["/", "/health", "/api/v1/banks", "/api/v1/banks/fab", "/api/v1/portfolio/summary", "/api/v1/goals", "/api/v1/tax/reports", "/api/v1/analytics/overview"])
def test_sample_contract(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert response.json()["data_mode"] == "synthetic"
    assert response.json()["live_data"] is False
    assert response.json()["freshness"] == "not_live"
    assert response.headers["cache-control"] == "no-store"

@pytest.mark.parametrize("method,path", [("post","/api/v1/auth/login"),("post","/api/v1/auth/refresh"),("post","/api/v1/auth/logout"),("post","/api/v1/banks/register"),("post","/api/v1/fees/charge"),("post","/api/v1/goals"),("post","/api/v1/documents/upload"),("put","/api/v1/users/example/tax-info"),("delete","/api/v1/goals/example"),("patch","/api/v1/users/example")])
def test_no_writes(client, method, path):
    r = client.request(method, path, json={"refresh_token":"arbitrary"})
    assert r.status_code == 403
    assert r.json()["code"] == "SANDBOX_READ_ONLY"
    assert "token" not in r.json()

def test_no_private_profile(client):
    assert client.get("/api/v1/auth/me", headers={"Authorization":"Bearer synthetic"}).status_code == 403

def test_unknown_bank(client):
    assert client.get("/api/v1/banks/not-a-bank").status_code == 404

def test_public_samples_are_not_personal_accounts(client):
    path = "/api/v1/portfolio/summary"
    responses = [client.get(path, headers={"X-Bank-Tenant":t,"Authorization":f"Bearer {t}"}).json() for t in ("fab","hsbc")]
    assert responses[0] == responses[1]
    data = responses[0]
    assert all(a["currency"] == data["currency"] for a in data["accounts"])
    assert sum(a["balance"] for a in data["accounts"]) == data["total_aum"]
