from __future__ import annotations

from dataclasses import dataclass

from netflow.domain.exceptions import InvalidFlowRecord


@dataclass(frozen=True, slots=True)
class PacketCount:
    value: int

    def __post_init__(self) -> None:
        if self.value < 0:
            raise InvalidFlowRecord(f"Packet count cannot be negative: {self.value}")

    def __str__(self) -> str:
        return str(self.value)
