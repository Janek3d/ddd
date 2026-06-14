from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from netflow.domain.exceptions import InvalidFlowRecord


class ProtocolName(str, Enum):
    TCP = "TCP"
    UDP = "UDP"
    ICMP = "ICMP"


@dataclass(frozen=True, slots=True)
class Protocol:
    name: ProtocolName

    @classmethod
    def from_string(cls, value: str) -> Protocol:
        normalized = value.strip().upper()
        try:
            return cls(name=ProtocolName(normalized))
        except ValueError as exc:
            raise InvalidFlowRecord(f"Unsupported protocol: {value}") from exc

    def __str__(self) -> str:
        return self.name.value
