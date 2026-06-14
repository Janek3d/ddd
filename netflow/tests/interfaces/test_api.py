import pytest
from django.test import Client


@pytest.fixture
def api_client() -> Client:
    return Client()


class TestFlowListAPI:
    def test_list_flows_csv_backend(self, api_client: Client, settings):
        settings.FLOW_REPOSITORY_BACKEND = "csv"
        response = api_client.get("/api/flows/?limit=5")
        assert response.status_code == 200
        body = response.json()
        assert body["count"] == 5
        assert body["results"][0]["flow_id"] == "flow-0001"

    def test_search_by_src_ip(self, api_client: Client, settings):
        settings.FLOW_REPOSITORY_BACKEND = "csv"
        response = api_client.get("/api/flows/?src_ip=10.0.0.1&limit=100")
        assert response.status_code == 200
        body = response.json()
        assert body["count"] > 0
        assert all(r["src_ip"] == "10.0.0.1" for r in body["results"])

    def test_invalid_ip_returns_400(self, api_client: Client, settings):
        settings.FLOW_REPOSITORY_BACKEND = "csv"
        response = api_client.get("/api/flows/?src_ip=not-an-ip")
        assert response.status_code == 400


class TestTopTalkersAPI:
    def test_not_implemented_returns_501(self, api_client: Client, settings):
        settings.FLOW_REPOSITORY_BACKEND = "csv"
        response = api_client.get("/api/flows/top-talkers/")
        assert response.status_code == 501
