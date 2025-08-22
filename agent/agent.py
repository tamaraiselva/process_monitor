#!/usr/bin/env python3

import os
import socket
import time
import json
import psutil
import requests
import platform
import shutil
from datetime import datetime, timezone

DEFAULT_CONFIG = {
    "backend_url": "http://127.0.0.1:8000/api/processes/ingest/",
    "api_key": "CHANGE_ME",
    "collect_interval_seconds": 0,
    "send_timeout_seconds": 10
}

def load_config():
    cfg_path = os.path.join(os.path.dirname(__file__), "config.json")
    if not os.path.exists(cfg_path):
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_CONFIG, f, indent=2)
        print(f"[agent] Created default config.json at {cfg_path}. Please edit API key / backend URL.")
    
    with open(cfg_path, "r", encoding="utf-8") as f:
        return json.load(f)

def collect_system_info():
    """Collect comprehensive system information"""
    # Memory info
    memory = psutil.virtual_memory()
    
    # Disk info (Windows compatible)
    try:
        disk_usage = shutil.disk_usage("C:\\")
    except:
        disk_usage = shutil.disk_usage(".")
    
    # CPU info
    cpu_info = {
        "processor": platform.processor() or "Unknown",
        "cpu_count": psutil.cpu_count(),
        "cpu_freq": psutil.cpu_freq().current if psutil.cpu_freq() else 0,
        "cpu_percent": psutil.cpu_percent(interval=1)
    }
    
    return {
        "hostname": socket.gethostname(),
        "operating_system": f"{platform.system()} {platform.release()}",
        "processor": cpu_info["processor"],
        "cpu_count": cpu_info["cpu_count"],
        "cpu_frequency_mhz": cpu_info["cpu_freq"],
        "cpu_usage_percent": cpu_info["cpu_percent"],
        "total_memory_gb": round(memory.total / (1024**3), 2),
        "available_memory_gb": round(memory.available / (1024**3), 2),
        "memory_usage_percent": memory.percent,
        "total_storage_gb": round(disk_usage.total / (1024**3), 2),
        "free_storage_gb": round(disk_usage.free / (1024**3), 2),
        "used_storage_gb": round((disk_usage.total - disk_usage.free) / (1024**3), 2)
    }

def collect_processes():
    procs = []
    for p in psutil.process_iter(attrs=["pid", "ppid", "name", "cpu_percent", "memory_info"]):
        info = p.info
        try:
            cpu = p.cpu_percent(interval=None)  # non-blocking snapshot (first call may be 0)
        except Exception:
            cpu = info.get("cpu_percent") or 0.0
        
        try:
            mem = p.memory_info().rss if p.is_running() else 0
        except Exception:
            mem = 0
        
        procs.append({
            "pid": int(info.get("pid", -1)),
            "ppid": int(info.get("ppid", -1)),
            "name": info.get("name") or "unknown",
            "cpu_percent": float(cpu or 0.0),
            "memory_bytes": int(mem or 0),
        })
    return procs

def build_payload(hostname):
    return {
        "hostname": hostname,
        "captured_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "system_info": collect_system_info(),
        "processes": collect_processes(),
    }

def send_payload(url, api_key, payload, timeout):
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": api_key
    }
    resp = requests.post(url, json=payload, headers=headers, timeout=timeout)
    if resp.status_code != 200:
        raise RuntimeError(f"Backend responded with {resp.status_code}: {resp.text}")
    return resp.json()

def main():
    cfg = load_config()
    hostname = socket.gethostname()
    interval = int(cfg.get("collect_interval_seconds", 0))
    
    while True:
        payload = build_payload(hostname)
        try:
            result = send_payload(cfg["backend_url"], cfg["api_key"], payload, cfg.get("send_timeout_seconds", 10))
            print(f"[agent] Sent {len(payload['processes'])} processes from {hostname} @ {payload['captured_at']} -> ok")
        except Exception as e:
            print(f"[agent] ERROR sending: {e}")
        
        if interval <= 0:
            break
        time.sleep(interval)

if __name__ == "__main__":
    main()
