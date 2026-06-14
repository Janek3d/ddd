from pathlib import Path

import pytest

from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_id import FlowId
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.infrastructure.repositories.csv_flow_repository import CsvFlowRepository

SAMPLE_CSV = Path(__file__).resolve().parents[3] / "sample_data" / "netflow_sample.csv"


@pytest.fixture
def csv_repo() -> CsvFlowRepository:
    return CsvFlowRepository(SAMPLE_CSV)


class TestCsvFlowRepository:
    def test_list_all_returns_records(self, csv_repo: CsvFlowRepository):
        records = csv_repo.list_all(limit=10)
        assert len(records) == 10

    def test_find_by_id(self, csv_repo: CsvFlowRepository):
        record = csv_repo.find_by_id(FlowId("flow-0001"))
        assert record is not None
        assert str(record.src_ip) == "10.0.0.1"

    def test_search_by_src_ip(self, csv_repo: CsvFlowRepository):
        criteria = FlowSearchCriteria(src_ip=IpAddress("10.0.0.1"))
        results = csv_repo.search(criteria)
        assert len(results) > 0
        assert all(str(r.src_ip) == "10.0.0.1" for r in results)

    def test_find_missing_id_returns_none(self, csv_repo: CsvFlowRepository):
        assert csv_repo.find_by_id(FlowId("flow-missing")) is None
