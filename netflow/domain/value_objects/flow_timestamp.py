from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from netflow.domain.exceptions import InvalidFlowRecord


@dataclass(frozen=True, slots=True)
class FlowTimestamp:
    value: datetime

    def __post_init__(self) -> None:
        if self.value.tzinfo is None:
            raise InvalidFlowRecord("Timestamp must be timezone-aware")

    def __str__(self) -> str:
        return self.value.isoformat()
