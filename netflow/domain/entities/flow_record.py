from __future__ import annotations

from dataclasses import dataclass

from netflow.domain.exceptions import InvalidFlowRecord
from netflow.domain.value_objects.byte_count import ByteCount
from netflow.domain.value_objects.flow_id import FlowId
from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.domain.value_objects.packet_count import PacketCount
from netflow.domain.value_objects.port import Port
from netflow.domain.value_objects.protocol import Protocol


@dataclass(frozen=True, slots=True)
class FlowRecord:
    """Aggregate root representing a single NetFlow record."""

    flow_id: FlowId
    src_ip: IpAddress
    dst_ip: IpAddress
    src_port: Port
    dst_port: Port
    protocol: Protocol
    bytes: ByteCount
    packets: PacketCount
    start_time: FlowTimestamp
    end_time: FlowTimestamp

    def __post_init__(self) -> None:
        if self.end_time.value < self.start_time.value:
            raise InvalidFlowRecord(
                f"end_time ({self.end_time}) must be >= start_time ({self.start_time})"
            )
