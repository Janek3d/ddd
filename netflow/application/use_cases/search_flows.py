from __future__ import annotations

from netflow.application.dtos import FlowDto
from netflow.domain.repositories.flow_repository import FlowRepository
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria


class SearchFlows:
    def __init__(self, repo: FlowRepository) -> None:
        self._repo = repo

    def execute(
        self,
        criteria: FlowSearchCriteria,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[FlowDto]:
        records = self._repo.search(criteria, limit=limit, offset=offset)
        return [FlowDto.from_entity(record) for record in records]
