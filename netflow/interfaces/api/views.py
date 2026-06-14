from __future__ import annotations

from datetime import datetime, timezone

from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from netflow.application.use_cases.get_top_talkers import GetTopTalkers
from netflow.application.use_cases.list_flows import ListFlows
from netflow.application.use_cases.search_flows import SearchFlows
from netflow.domain.exceptions import DomainError, InvalidFlowRecord
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_timestamp import FlowTimestamp
from netflow.domain.value_objects.ip_address import IpAddress
from netflow.domain.value_objects.protocol import Protocol
from netflow.infrastructure.repositories.factory import get_flow_repository
from netflow.interfaces.api.serializers import FlowSerializer, TopTalkerSerializer


class FlowListView(APIView):
    def get(self, request: Request) -> Response:
        repo = get_flow_repository()
        limit = int(request.query_params.get("limit", 100))
        offset = int(request.query_params.get("offset", 0))

        try:
            criteria = _criteria_from_query(request)
        except InvalidFlowRecord as exc:
            return Response({"error": str(exc)}, status=400)

        if criteria.is_empty():
            results = ListFlows(repo).execute(limit=limit, offset=offset)
        else:
            results = SearchFlows(repo).execute(criteria, limit=limit, offset=offset)

        data = [FlowSerializer.from_dto(dto) for dto in results]
        return Response({"count": len(data), "results": data})


class TopTalkersView(APIView):
    def get(self, request: Request) -> Response:
        repo = get_flow_repository()
        limit = int(request.query_params.get("limit", 10))

        try:
            results = GetTopTalkers(repo).execute(limit=limit)
        except NotImplementedError as exc:
            return Response({"error": str(exc)}, status=501)
        except DomainError as exc:
            return Response({"error": str(exc)}, status=400)

        data = [TopTalkerSerializer.from_dto(dto) for dto in results]
        return Response({"count": len(data), "results": data})


def _criteria_from_query(request: Request) -> FlowSearchCriteria:
    src_ip = request.query_params.get("src_ip")
    dst_ip = request.query_params.get("dst_ip")
    protocol = request.query_params.get("protocol")
    start_time = request.query_params.get("start_time")
    end_time = request.query_params.get("end_time")

    return FlowSearchCriteria(
        src_ip=IpAddress(src_ip) if src_ip else None,
        dst_ip=IpAddress(dst_ip) if dst_ip else None,
        protocol=Protocol.from_string(protocol) if protocol else None,
        start_time=_parse_timestamp(start_time) if start_time else None,
        end_time=_parse_timestamp(end_time) if end_time else None,
    )


def _parse_timestamp(value: str) -> FlowTimestamp:
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return FlowTimestamp(dt)
