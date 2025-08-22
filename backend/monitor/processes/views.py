from django.shortcuts import render
from django.db import transaction
from django.utils.dateparse import parse_datetime
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseForbidden
from rest_framework.decorators import api_view
from .models import Agent, ProcessSnapshot, Process

def index(request):
    return render(request, "index.html")

def _check_api_key(request):
    api_key = request.headers.get("X-API-KEY")
    if not api_key:
        return False
    
    # Either match by provided hostname in body or accept any agent with that key.
    try:
        data = request.data if hasattr(request, "data") else {}
    except Exception:
        data = {}
    
    hostname = data.get("hostname")
    if hostname:
        try:
            agent = Agent.objects.get(hostname=hostname, api_key=api_key)
            return True
        except Agent.DoesNotExist:
            return False
    
    # fallback: allow if any agent has the key (first registration flows)
    return Agent.objects.filter(api_key=api_key).exists()

@api_view(["POST"])
def ingest_processes(request):
    if not _check_api_key(request):
        return HttpResponseForbidden("Invalid API key or hostname.")
    
    payload = request.data
    hostname = payload.get("hostname")
    captured_at = payload.get("captured_at")
    system_info = payload.get("system_info", {})
    processes = payload.get("processes", [])
    
    if not hostname or not captured_at:
        return HttpResponseBadRequest("hostname and captured_at required")
    
    dt = parse_datetime(captured_at)
    if dt is None:
        return HttpResponseBadRequest("captured_at must be ISO 8601 datetime.")
    
    with transaction.atomic():
        snap = ProcessSnapshot.objects.create(
            hostname=hostname, 
            captured_at=dt,
            operating_system=system_info.get("operating_system", ""),
            processor=system_info.get("processor", ""),
            cpu_count=system_info.get("cpu_count", 0),
            cpu_frequency_mhz=system_info.get("cpu_frequency_mhz", 0.0),
            cpu_usage_percent=system_info.get("cpu_usage_percent", 0.0),
            total_memory_gb=system_info.get("total_memory_gb", 0.0),
            available_memory_gb=system_info.get("available_memory_gb", 0.0),
            memory_usage_percent=system_info.get("memory_usage_percent", 0.0),
            total_storage_gb=system_info.get("total_storage_gb", 0.0),
            free_storage_gb=system_info.get("free_storage_gb", 0.0),
            used_storage_gb=system_info.get("used_storage_gb", 0.0)
        )
        objs = [
            Process(
                snapshot=snap,
                pid=p.get("pid", -1),
                ppid=p.get("ppid", -1),
                name=p.get("name", "unknown"),
                cpu_percent=p.get("cpu_percent", 0.0),
                memory_bytes=p.get("memory_bytes", 0)
            ) for p in processes
        ]
        Process.objects.bulk_create(objs, batch_size=1000)
    
    return JsonResponse({"status": "ok", "snapshot_id": snap.id, "count": len(processes)})

@api_view(["GET"])
def latest_snapshot(request, hostname: str):
    snap = ProcessSnapshot.objects.filter(hostname=hostname).order_by("-captured_at").first()
    if not snap:
        return JsonResponse({"hostname": hostname, "captured_at": None, "processes": []})
    
    data = {
        "hostname": hostname,
        "captured_at": snap.captured_at.isoformat().replace("+00:00", "Z"),
        "system_info": {
            "operating_system": snap.operating_system,
            "processor": snap.processor,
            "cpu_count": snap.cpu_count,
            "cpu_frequency_mhz": snap.cpu_frequency_mhz,
            "cpu_usage_percent": snap.cpu_usage_percent,
            "total_memory_gb": snap.total_memory_gb,
            "available_memory_gb": snap.available_memory_gb,
            "memory_usage_percent": snap.memory_usage_percent,
            "total_storage_gb": snap.total_storage_gb,
            "free_storage_gb": snap.free_storage_gb,
            "used_storage_gb": snap.used_storage_gb
        },
        "processes": list(snap.processes.values("pid", "ppid", "name", "cpu_percent", "memory_bytes"))
    }
    return JsonResponse(data)

@api_view(["GET"])
def list_hosts(request):
    hosts = (
        ProcessSnapshot.objects
        .values_list("hostname", flat=True)
        .distinct()
        .order_by("hostname")
    )
    return JsonResponse({"hosts": list(hosts)})
