from __future__ import annotations

from dataclasses import dataclass

from netflow.domain.exceptions import InvalidFlowRecord


@dataclass(frozen=True, slots=True)
class Port:
    value: int

    def __post_init__(self) -> None:
        if not 0 <= self.value <= 65535:
            raise InvalidFlowRecord(f"Port out of range: {self.value}")

    def __str__(self) -> str:
        return str(self.value)
