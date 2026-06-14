from __future__ import annotations

from netflow.application.dtos import TopTalkerDto
from netflow.domain.repositories.flow_repository import FlowRepository


class GetTopTalkers:
    """Aggregate flows by source IP and rank by total bytes.

    TODO (Exercise B): Implement this use case yourself.
    See LEARNING.md for hints and acceptance criteria.
    """

    def __init__(self, repo: FlowRepository) -> None:
        self._repo = repo

    def execute(self, *, limit: int = 10) -> list[TopTalkerDto]:
        raise NotImplementedError(
            "GetTopTalkers is your exercise — implement in application/use_cases/get_top_talkers.py"
        )
