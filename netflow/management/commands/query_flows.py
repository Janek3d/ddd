from __future__ import annotations

from datetime import datetime, timezone

from django.core.management.base import BaseCommand

from netflow.application.use_cases.list_flows import ListFlows
from netflow.application.use_cases.search_flows import SearchFlows
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.domain.value_objects.protocol import Protocol
from netflow.infrastructure.repositories.factory import get_flow_repository


class Command(BaseCommand):
    help = "Query NetFlow records using the configured repository backend."

    def add_arguments(self, parser):
        parser.add_argument("--src-ip", type=str, help="Filter by source IP")
        parser.add_argument("--dst-ip", type=str, help="Filter by destination IP")
        parser.add_argument("--protocol", type=str, help="Filter by protocol (TCP, UDP, ICMP)")
        parser.add_argument("--start-time", type=str, help="Filter flows starting after (ISO 8601)")
        parser.add_argument("--end-time", type=str, help="Filter flows ending before (ISO 8601)")
        parser.add_argument("--limit", type=int, default=10, help="Max results to show")
        parser.add_argument("--offset", type=int, default=0, help="Pagination offset")

    def handle(self, *args, **options):
        repo = get_flow_repository()
        limit = options["limit"]
        offset = options["offset"]

        criteria = _build_criteria(options)
        if criteria.is_empty():
            use_case = ListFlows(repo)
            results = use_case.execute(limit=limit, offset=offset)
        else:
            use_case = SearchFlows(repo)
            results = use_case.execute(criteria, limit=limit, offset=offset)

        if not results:
            self.stdout.write("No flows found.")
            return

        for flow in results:
            self.stdout.write(
                f"{flow.flow_id}: {flow.src_ip}:{flow.src_port} -> "
                f"{flow.dst_ip}:{flow.dst_port} [{flow.protocol}] "
                f"{flow.bytes} bytes, {flow.packets} pkts "
                f"({flow.start_time} - {flow.end_time})"
            )

        self.stdout.write(self.style.SUCCESS(f"\n{len(results)} flow(s) shown"))


def _build_criteria(options: dict) -> FlowSearchCriteria:
    def parse_ts(value: str) -> FlowTimestamp:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return FlowTimestamp(dt)

    return FlowSearchCriteria(
        src_ip=IpAddress(options["src_ip"]) if options.get("src_ip") else None,
        dst_ip=IpAddress(options["dst_ip"]) if options.get("dst_ip") else None,
        protocol=Protocol.from_string(options["protocol"]) if options.get("protocol") else None,
        start_time=parse_ts(options["start_time"]) if options.get("start_time") else None,
        end_time=parse_ts(options["end_time"]) if options.get("end_time") else None,
    )
