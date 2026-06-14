from __future__ import annotations

INDEX_NAME = "netflow-flows"

INDEX_MAPPING = {
    "mappings": {
        "properties": {
            "flow_id": {"type": "keyword"},
            "src_ip": {"type": "ip"},
            "dst_ip": {"type": "ip"},
            "src_port": {"type": "integer"},
            "dst_port": {"type": "integer"},
            "protocol": {"type": "keyword"},
            "bytes": {"type": "long"},
            "packets": {"type": "integer"},
            "start_time": {"type": "date"},
            "end_time": {"type": "date"},
        }
    }
}
