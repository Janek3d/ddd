from __future__ import annotations

from netflow.application.dtos import FlowDto
from netflow.domain.repositories.flow_repository import FlowRepository


class ListFlows:
    def __init__(self, repo: FlowRepository) -> None:
        self._repo = repo

    def execute(self, *, limit: int = 100, offset: int = 0) -> list[FlowDto]:
        records = self._repo.list_all(limit=limit, offset=offset)
        return [FlowDto.from_entity(record) for record in records]
