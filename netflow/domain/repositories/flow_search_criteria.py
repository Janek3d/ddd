from __future__ import annotations

from dataclasses import dataclass

from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.domain.value_objects.protocol import Protocol


@dataclass(frozen=True, slots=True)
class FlowSearchCriteria:
    src_ip: IpAddress | None = None
    dst_ip: IpAddress | None = None
    protocol: Protocol | None = None
    start_time: FlowTimestamp | None = None
    end_time: FlowTimestamp | None = None

    def is_empty(self) -> bool:
        return (
            self.src_ip is None
            and self.dst_ip is None
            and self.protocol is None
            and self.start_time is None
            and self.end_time is None
        )
