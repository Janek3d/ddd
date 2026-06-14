from __future__ import annotations

from dataclasses import dataclass

from netflow.domain.exceptions import InvalidFlowRecord


@dataclass(frozen=True, slots=True)
class ByteCount:
    value: int

    def __post_init__(self) -> None:
        if self.value < 0:
            raise InvalidFlowRecord(f"Byte count cannot be negative: {self.value}")

    def __add__(self, other: ByteCount) -> ByteCount:
        return ByteCount(self.value + other.value)

    def __str__(self) -> str:
        return str(self.value)
