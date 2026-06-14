from __future__ import annotations

from netflow.application.use_cases.list_flows import ListFlows
from netflow.application.use_cases.search_flows import SearchFlows
from netflow.domain.repositories.flow_repository import FlowRepository
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria

from netflow.application.dtos import FlowDto


class FlowQueryService:
    """Optional facade over list/search use cases."""

    def __init__(self, repo: FlowRepository) -> None:
        self._list_flows = ListFlows(repo)
        self._search_flows = SearchFlows(repo)

    def list_flows(self, *, limit: int = 100, offset: int = 0) -> list[FlowDto]:
        return self._list_flows.execute(limit=limit, offset=offset)

    def search_flows(
        self,
        criteria: FlowSearchCriteria,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[FlowDto]:
        return self._search_flows.execute(criteria, limit=limit, offset=offset)
