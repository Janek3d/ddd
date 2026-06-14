from __future__ import annotations

from datetime import datetime, timezone

import pytest

from netflow.application.use_cases.list_flows import ListFlows
from netflow.application.use_cases.search_flows import SearchFlows
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.infrastructure.repositories.fake_flow_repository import FakeFlowRepository
from netflow.tests.domain.test_value_objects_and_flow_record import _sample_flow


@pytest.fixture
def fake_repo() -> FakeFlowRepository:
    repo = FakeFlowRepository()
    repo.add(_sample_flow())
    return repo


class TestListFlows:
    def test_returns_dtos(self, fake_repo: FakeFlowRepository):
        use_case = ListFlows(fake_repo)
        results = use_case.execute()
        assert len(results) == 1
        assert results[0].flow_id == "flow-0001"
        assert results[0].src_ip == "10.0.0.1"


class TestSearchFlows:
    def test_search_by_src_ip(self, fake_repo: FakeFlowRepository):
        use_case = SearchFlows(fake_repo)
        criteria = FlowSearchCriteria(src_ip=IpAddress("10.0.0.1"))
        results = use_case.execute(criteria)
        assert len(results) == 1

    def test_search_no_match(self, fake_repo: FakeFlowRepository):
        use_case = SearchFlows(fake_repo)
        criteria = FlowSearchCriteria(src_ip=IpAddress("172.16.0.1"))
        results = use_case.execute(criteria)
        assert results == []

    def test_search_by_time_range(self, fake_repo: FakeFlowRepository):
        use_case = SearchFlows(fake_repo)
        criteria = FlowSearchCriteria(
            start_time=FlowTimestamp(datetime(2025, 6, 1, 7, 0, 0, tzinfo=timezone.utc)),
            end_time=FlowTimestamp(datetime(2025, 6, 1, 9, 0, 0, tzinfo=timezone.utc)),
        )
        results = use_case.execute(criteria)
        assert len(results) == 1
