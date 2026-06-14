from __future__ import annotations

from typing import Protocol

from netflow.domain.entities.flow_record import FlowRecord
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_id import FlowId


class FlowRepository(Protocol):
    """Port for persisting and querying flow records.

    Implementations live in infrastructure (CSV, Elasticsearch, etc.).
    """

    def find_by_id(self, flow_id: FlowId) -> FlowRecord | None: ...

    def search(
        self,
        criteria: FlowSearchCriteria,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[FlowRecord]: ...

    def list_all(self, *, limit: int = 100, offset: int = 0) -> list[FlowRecord]: ...
