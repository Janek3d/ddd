from __future__ import annotations

from datetime import datetime
from typing import Any

from netflow.domain.entities.flow_record import FlowRecord
from netflow.domain.value_objects.byte_count import ByteCount
from netflow.domain.value_objects.flow_id import FlowId
from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.domain.value_objects.packet_count import PacketCount
from netflow.domain.value_objects.port import Port
from netflow.domain.value_objects.protocol import Protocol


def flow_record_to_document(flow: FlowRecord) -> dict[str, Any]:
    """Serialize a domain FlowRecord to a storage-neutral document."""
    return {
        "flow_id": flow.flow_id.value,
        "src_ip": str(flow.src_ip),
        "dst_ip": str(flow.dst_ip),
        "src_port": flow.src_port.value,
        "dst_port": flow.dst_port.value,
        "protocol": str(flow.protocol),
        "bytes": flow.bytes.value,
        "packets": flow.packets.value,
        "start_time": flow.start_time.value.isoformat(),
        "end_time": flow.end_time.value.isoformat(),
    }


def document_to_flow_record(data: dict[str, Any]) -> FlowRecord:
    """Deserialize a storage document into a domain FlowRecord."""
    return FlowRecord(
        flow_id=FlowId(str(data["flow_id"])),
        src_ip=IpAddress(str(data["src_ip"])),
        dst_ip=IpAddress(str(data["dst_ip"])),
        src_port=Port(int(data["src_port"])),
        dst_port=Port(int(data["dst_port"])),
        protocol=Protocol.from_string(str(data["protocol"])),
        bytes=ByteCount(int(data["bytes"])),
        packets=PacketCount(int(data["packets"])),
        start_time=FlowTimestamp(datetime.fromisoformat(str(data["start_time"]))),
        end_time=FlowTimestamp(datetime.fromisoformat(str(data["end_time"]))),
    )
