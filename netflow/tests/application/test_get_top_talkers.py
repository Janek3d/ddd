import pytest

from netflow.application.use_cases.get_top_talkers import GetTopTalkers
from netflow.infrastructure.repositories.fake_flow_repository import FakeFlowRepository


class TestGetTopTalkers:
    """Skeleton test — will pass once you implement GetTopTalkers (Exercise B)."""

    @pytest.mark.skip(reason="Exercise B: implement GetTopTalkers first")
    def test_groups_by_src_ip_and_sums_bytes(self):
        repo = FakeFlowRepository()
        use_case = GetTopTalkers(repo)
        results = use_case.execute(limit=5)
        assert len(results) <= 5
        assert results[0].total_bytes >= results[-1].total_bytes
