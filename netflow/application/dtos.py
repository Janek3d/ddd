from __future__ import annotations

from dataclasses import dataclass

from netflow.domain.entities.flow_record import FlowRecord


@dataclass(frozen=True, slots=True)
class FlowDto:
    flow_id: str
    src_ip: str
    dst_ip: str
    src_port: int
    dst_port: int
    protocol: str
    bytes: int
    packets: int
    start_time: str
    end_time: str

    @classmethod
    def from_entity(cls, flow: FlowRecord) -> FlowDto:
        return cls(
            flow_id=flow.flow_id.value,
            src_ip=str(flow.src_ip),
            dst_ip=str(flow.dst_ip),
            src_port=flow.src_port.value,
            dst_port=flow.dst_port.value,
            protocol=str(flow.protocol),
            bytes=flow.bytes.value,
            packets=flow.packets.value,
            start_time=str(flow.start_time),
            end_time=str(flow.end_time),
        )


@dataclass(frozen=True, slots=True)
class TopTalkerDto:
    src_ip: str
    total_bytes: int
    flow_count: int
