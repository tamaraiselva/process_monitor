from rest_framework import serializers
from .models import ProcessSnapshot, Process

class ProcessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Process
        fields = ["pid", "ppid", "name", "cpu_percent", "memory_bytes"]

class ProcessSnapshotSerializer(serializers.ModelSerializer):
    processes = ProcessSerializer(many=True)

    class Meta:
        model = ProcessSnapshot
        fields = ["hostname", "captured_at", "processes"]
