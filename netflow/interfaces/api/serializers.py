from dataclasses import asdict

from rest_framework import serializers

from netflow.application.dtos import FlowDto, TopTalkerDto


class FlowSerializer(serializers.Serializer):
    flow_id = serializers.CharField()
    src_ip = serializers.CharField()
    dst_ip = serializers.CharField()
    src_port = serializers.IntegerField()
    dst_port = serializers.IntegerField()
    protocol = serializers.CharField()
    bytes = serializers.IntegerField()
    packets = serializers.IntegerField()
    start_time = serializers.CharField()
    end_time = serializers.CharField()

    @classmethod
    def from_dto(cls, dto: FlowDto) -> dict:
        return cls(asdict(dto)).data


class TopTalkerSerializer(serializers.Serializer):
    src_ip = serializers.CharField()
    total_bytes = serializers.IntegerField()
    flow_count = serializers.IntegerField()

    @classmethod
    def from_dto(cls, dto: TopTalkerDto) -> dict:
        return cls(asdict(dto)).data
