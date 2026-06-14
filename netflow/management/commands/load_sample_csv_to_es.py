from __future__ import annotations

import csv
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from netflow.infrastructure.elasticsearch.client import create_elasticsearch_client, ensure_index
from netflow.infrastructure.mappers.flow_mapper import document_to_flow_record


class Command(BaseCommand):
    help = "Load sample NetFlow CSV data into Elasticsearch."

    def add_arguments(self, parser):
        parser.add_argument(
            "--csv-path",
            type=str,
            default=str(settings.NETFLOW_CSV_PATH),
            help="Path to CSV file to index",
        )
        parser.add_argument(
            "--recreate",
            action="store_true",
            help="Delete and recreate the index before loading",
        )

    def handle(self, *args, **options):
        csv_path = Path(options["csv_path"])
        index = settings.ELASTICSEARCH_INDEX
        client = create_elasticsearch_client(settings.ELASTICSEARCH_URL)

        if options["recreate"] and client.indices.exists(index=index):
            client.indices.delete(index=index)
            self.stdout.write(f"Deleted index {index}")

        ensure_index(client, index)

        operations = []
        with csv_path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                flow = document_to_flow_record(row)
                doc = {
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
                operations.append({"index": {"_index": index, "_id": flow.flow_id.value}})
                operations.append(doc)

        if not operations:
            self.stdout.write(self.style.WARNING("No records found in CSV"))
            return

        response = client.bulk(operations=operations, refresh=True)
        if response.get("errors"):
            self.stderr.write(self.style.ERROR("Bulk indexing reported errors"))
        else:
            count = len(operations) // 2
            self.stdout.write(self.style.SUCCESS(f"Indexed {count} flow records into {index}"))
