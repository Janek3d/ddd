from __future__ import annotations

from netflow.domain.entities.flow_record import FlowRecord
from netflow.domain.repositories.flow_repository import FlowRepository
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_id import FlowId


class FakeFlowRepository(FlowRepository):
    """In-memory repository for unit tests."""

    def __init__(self, records: list[FlowRecord] | None = None) -> None:
        self._records: list[FlowRecord] = list(records or [])

    def add(self, record: FlowRecord) -> None:
        self._records.append(record)

    def find_by_id(self, flow_id: FlowId) -> FlowRecord | None:
        for record in self._records:
            if record.flow_id == flow_id:
                return record
        return None

    def search(
        self,
        criteria: FlowSearchCriteria,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[FlowRecord]:
        from netflow.infrastructure.repositories.csv_flow_repository import _matches_criteria

        if criteria.is_empty():
            return self.list_all(limit=limit, offset=offset)

        matched = [r for r in self._records if _matches_criteria(r, criteria)]
        return matched[offset : offset + limit]

    def list_all(self, *, limit: int = 100, offset: int = 0) -> list[FlowRecord]:
        return self._records[offset : offset + limit]
