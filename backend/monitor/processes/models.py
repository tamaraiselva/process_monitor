from django.db import models

class Agent(models.Model):
    hostname = models.CharField(max_length=255, unique=True)
    api_key = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hostname}"

class ProcessSnapshot(models.Model):
    hostname = models.CharField(max_length=255)
    captured_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    # System Information
    operating_system = models.CharField(max_length=255, blank=True)
    processor = models.CharField(max_length=255, blank=True)
    cpu_count = models.IntegerField(default=0)
    cpu_frequency_mhz = models.FloatField(default=0.0)
    cpu_usage_percent = models.FloatField(default=0.0)
    total_memory_gb = models.FloatField(default=0.0)
    available_memory_gb = models.FloatField(default=0.0)
    memory_usage_percent = models.FloatField(default=0.0)
    total_storage_gb = models.FloatField(default=0.0)
    free_storage_gb = models.FloatField(default=0.0)
    used_storage_gb = models.FloatField(default=0.0)

    class Meta:
        indexes = [
            models.Index(fields=["hostname", "-captured_at"]),
        ]

    def __str__(self):
        return f"{self.hostname} @ {self.captured_at.isoformat()}"

class Process(models.Model):
    snapshot = models.ForeignKey(ProcessSnapshot, on_delete=models.CASCADE, related_name="processes")
    pid = models.IntegerField()
    ppid = models.IntegerField()
    name = models.CharField(max_length=255)
    cpu_percent = models.FloatField()
    memory_bytes = models.BigIntegerField()

    class Meta:
        indexes = [
            models.Index(fields=["snapshot", "ppid"]),
            models.Index(fields=["snapshot", "pid"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.pid})"
