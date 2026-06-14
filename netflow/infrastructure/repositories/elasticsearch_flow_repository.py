from __future__ import annotations

from typing import Any

from elasticsearch import Elasticsearch

from netflow.domain.entities.flow_record import FlowRecord
from netflow.domain.repositories.flow_repository import FlowRepository
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_id import FlowId
from netflow.infrastructure.mappers.flow_mapper import document_to_flow_record


class ElasticsearchFlowRepository(FlowRepository):
    """Reads NetFlow records from an Elasticsearch index."""

    def __init__(self, url: str, index: str, client: Elasticsearch | None = None) -> None:
        self._index = index
        self._client = client or Elasticsearch(url)

    def find_by_id(self, flow_id: FlowId) -> FlowRecord | None:
        response = self._client.search(
            index=self._index,
            query={"term": {"flow_id": flow_id.value}},
            size=1,
        )
        hits = response["hits"]["hits"]
        if not hits:
            return None
        return document_to_flow_record(hits[0]["_source"])

    def search(
        self,
        criteria: FlowSearchCriteria,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[FlowRecord]:
        if criteria.is_empty():
            return self.list_all(limit=limit, offset=offset)

        query = {"bool": {"filter": _build_filters(criteria)}}
        response = self._client.search(
            index=self._index,
            query=query,
            from_=offset,
            size=limit,
            sort=[{"start_time": "asc"}],
        )
        return [document_to_flow_record(hit["_source"]) for hit in response["hits"]["hits"]]

    def list_all(self, *, limit: int = 100, offset: int = 0) -> list[FlowRecord]:
        response = self._client.search(
            index=self._index,
            query={"match_all": {}},
            from_=offset,
            size=limit,
            sort=[{"start_time": "asc"}],
        )
        return [document_to_flow_record(hit["_source"]) for hit in response["hits"]["hits"]]


def _build_filters(criteria: FlowSearchCriteria) -> list[dict[str, Any]]:
    filters: list[dict[str, Any]] = []

    if criteria.src_ip is not None:
        filters.append({"term": {"src_ip": str(criteria.src_ip)}})
    if criteria.dst_ip is not None:
        filters.append({"term": {"dst_ip": str(criteria.dst_ip)}})
    if criteria.protocol is not None:
        filters.append({"term": {"protocol": str(criteria.protocol)}})
    if criteria.start_time is not None:
        filters.append({"range": {"start_time": {"gte": criteria.start_time.value.isoformat()}}})
    if criteria.end_time is not None:
        filters.append({"range": {"end_time": {"lte": criteria.end_time.value.isoformat()}}})

    return filters
