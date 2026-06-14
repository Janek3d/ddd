from __future__ import annotations

from elasticsearch import Elasticsearch

from netflow.infrastructure.elasticsearch.mapping import INDEX_MAPPING


def create_elasticsearch_client(url: str) -> Elasticsearch:
    return Elasticsearch(url)


def ensure_index(client: Elasticsearch, index: str) -> None:
    if not client.indices.exists(index=index):
        client.indices.create(index=index, mappings=INDEX_MAPPING["mappings"])
