from __future__ import annotations

import ipaddress
from dataclasses import dataclass

from netflow.domain.exceptions import InvalidFlowRecord


@dataclass(frozen=True, slots=True)
class IpAddress:
    value: str

    def __post_init__(self) -> None:
        try:
            ipaddress.ip_address(self.value)
        except ValueError as exc:
            raise InvalidFlowRecord(f"Invalid IP address: {self.value}") from exc

    def __str__(self) -> str:
        return self.value
