from __future__ import annotations

import csv
from pathlib import Path

from netflow.domain.entities.flow_record import FlowRecord
from netflow.domain.repositories.flow_repository import FlowRepository
from netflow.domain.repositories.flow_search_criteria import FlowSearchCriteria
from netflow.domain.value_objects.flow_id import FlowId
from netflow.infrastructure.mappers.flow_mapper import document_to_flow_record


class CsvFlowRepository(FlowRepository):
    """Reads NetFlow records from a CSV file."""

    def __init__(self, csv_path: Path) -> None:
        self._csv_path = csv_path
        self._cache: list[FlowRecord] | None = None

    def _load(self) -> list[FlowRecord]:
        if self._cache is not None:
            return self._cache

        records: list[FlowRecord] = []
        with self._csv_path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                records.append(document_to_flow_record(row))
        self._cache = records
        return records

    def find_by_id(self, flow_id: FlowId) -> FlowRecord | None:
        for record in self._load():
            if record.flow_id == flow_id:
                return record
        return None

    def search(
        self,
        criteria: FlowSearchCriteria,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[FlowRecord]:
        if criteria.is_empty():
            return self.list_all(limit=limit, offset=offset)

        results: list[FlowRecord] = []
        for record in self._load():
            if not _matches_criteria(record, criteria):
                continue
            results.append(record)
        return results[offset : offset + limit]

    def list_all(self, *, limit: int = 100, offset: int = 0) -> list[FlowRecord]:
        records = self._load()
        return records[offset : offset + limit]


def _matches_criteria(record: FlowRecord, criteria: FlowSearchCriteria) -> bool:
    if criteria.src_ip is not None and record.src_ip != criteria.src_ip:
        return False
    if criteria.dst_ip is not None and record.dst_ip != criteria.dst_ip:
        return False
    if criteria.protocol is not None and record.protocol != criteria.protocol:
        return False
    if criteria.start_time is not None and record.start_time.value < criteria.start_time.value:
        return False
    if criteria.end_time is not None and record.end_time.value > criteria.end_time.value:
        return False
    return True
