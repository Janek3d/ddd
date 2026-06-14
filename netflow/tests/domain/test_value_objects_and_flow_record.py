from __future__ import annotations

from datetime import datetime, timezone

import pytest

from netflow.domain.entities.flow_record import FlowRecord
from netflow.domain.exceptions import InvalidFlowRecord
from netflow.domain.value_objects.byte_count import ByteCount
from netflow.domain.value_objects.flow_id import FlowId
from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.domain.value_objects.packet_count import PacketCount
from netflow.domain.value_objects.port import Port
from netflow.domain.value_objects.protocol import Protocol, ProtocolName


def _sample_flow() -> FlowRecord:
    start = FlowTimestamp(datetime(2025, 6, 1, 8, 0, 0, tzinfo=timezone.utc))
    end = FlowTimestamp(datetime(2025, 6, 1, 8, 5, 0, tzinfo=timezone.utc))
    return FlowRecord(
        flow_id=FlowId("flow-0001"),
        src_ip=IpAddress("10.0.0.1"),
        dst_ip=IpAddress("192.168.0.1"),
        src_port=Port(45123),
        dst_port=Port(443),
        protocol=Protocol(name=ProtocolName.TCP),
        bytes=ByteCount(125430),
        packets=PacketCount(892),
        start_time=start,
        end_time=end,
    )


class TestIpAddress:
    def test_valid_ipv4(self):
        ip = IpAddress("10.0.0.1")
        assert str(ip) == "10.0.0.1"

    def test_invalid_ip_raises(self):
        with pytest.raises(InvalidFlowRecord):
            IpAddress("not-an-ip")


class TestPort:
    def test_valid_port(self):
        assert Port(443).value == 443

    def test_invalid_port_raises(self):
        with pytest.raises(InvalidFlowRecord):
            Port(70000)


class TestProtocol:
    def test_from_string(self):
        assert str(Protocol.from_string("tcp")) == "TCP"

    def test_invalid_protocol_raises(self):
        with pytest.raises(InvalidFlowRecord):
            Protocol.from_string("GRE")


class TestFlowRecord:
    def test_valid_flow(self):
        flow = _sample_flow()
        assert flow.flow_id.value == "flow-0001"

    def test_end_before_start_raises(self):
        start = FlowTimestamp(datetime(2025, 6, 1, 9, 0, 0, tzinfo=timezone.utc))
        end = FlowTimestamp(datetime(2025, 6, 1, 8, 0, 0, tzinfo=timezone.utc))
        with pytest.raises(InvalidFlowRecord):
            FlowRecord(
                flow_id=FlowId("flow-bad"),
                src_ip=IpAddress("10.0.0.1"),
                dst_ip=IpAddress("192.168.0.1"),
                src_port=Port(1024),
                dst_port=Port(443),
                protocol=Protocol(name=ProtocolName.TCP),
                bytes=ByteCount(100),
                packets=PacketCount(1),
                start_time=start,
                end_time=end,
            )


class TestByteCount:
    def test_addition(self):
        total = ByteCount(100) + ByteCount(200)
        assert total.value == 300
