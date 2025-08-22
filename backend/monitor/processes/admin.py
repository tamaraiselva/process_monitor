from django.contrib import admin
from .models import Agent, ProcessSnapshot, Process

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ("hostname", "api_key", "created_at")
    search_fields = ("hostname", "api_key")

@admin.register(ProcessSnapshot)
class ProcessSnapshotAdmin(admin.ModelAdmin):
    list_display = ("hostname", "captured_at", "created_at")
    list_filter = ("hostname",)
    ordering = ("-captured_at",)

@admin.register(Process)
class ProcessAdmin(admin.ModelAdmin):
    list_display = ("snapshot", "name", "pid", "ppid", "cpu_percent", "memory_bytes")
    list_filter = ("snapshot__hostname",)
    search_fields = ("name",)
