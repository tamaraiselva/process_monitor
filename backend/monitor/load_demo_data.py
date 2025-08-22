import os
import sys
import django
from datetime import datetime, timezone

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monitor.settings.base')
django.setup()

from processes.models import Agent, ProcessSnapshot, Process

def load_demo_data():
    print("Loading demo data into database...")
    
    # Create demo agents
    agent1, _ = Agent.objects.get_or_create(
        hostname="Dell",
        defaults={"api_key": "hPbyOaRIAAXqd8GkkA_4XzT8jBYXnVLQ"}
    )
    
    agent2, _ = Agent.objects.get_or_create(
        hostname="LAPTOP-DEMO",
        defaults={"api_key": "demo-key-123"}
    )
    
    # Create demo snapshots with system info
    snapshot1 = ProcessSnapshot.objects.create(
        hostname="Dell",
        captured_at=datetime.now(timezone.utc),
        operating_system="Windows 11",
        processor="Intel64 Family 6 Model 142 Stepping 10, GenuineIntel",
        cpu_count=8,
        cpu_frequency_mhz=1792.0,
        cpu_usage_percent=25.5,
        total_memory_gb=7.90,
        available_memory_gb=2.15,
        memory_usage_percent=72.8,
        total_storage_gb=136.73,
        free_storage_gb=15.42,
        used_storage_gb=121.31
    )
    
    snapshot2 = ProcessSnapshot.objects.create(
        hostname="LAPTOP-DEMO",
        captured_at=datetime.now(timezone.utc),
        operating_system="Windows 10 Pro",
        processor="AMD Ryzen 7 3700X",
        cpu_count=16,
        cpu_frequency_mhz=3600.0,
        cpu_usage_percent=15.2,
        total_memory_gb=32.0,
        available_memory_gb=18.5,
        memory_usage_percent=42.2,
        total_storage_gb=1000.0,
        free_storage_gb=650.0,
        used_storage_gb=350.0
    )
    
    # Create demo processes for Dell
    demo_processes_dell = [
        {"pid": 0, "ppid": 0, "name": "System Idle Process", "cpu_percent": 95.0, "memory_bytes": 0},
        {"pid": 4, "ppid": 0, "name": "System", "cpu_percent": 0.1, "memory_bytes": 1024*1024},
        {"pid": 1076, "ppid": 4, "name": "services.exe", "cpu_percent": 0.2, "memory_bytes": 8*1024*1024},
        {"pid": 1264, "ppid": 4, "name": "winlogon.exe", "cpu_percent": 0.0, "memory_bytes": 4*1024*1024},
        {"pid": 2532, "ppid": 1076, "name": "Kiro.exe", "cpu_percent": 2.5, "memory_bytes": 210*1024*1024},
        {"pid": 5328, "ppid": 1076, "name": "MsMpEng.exe", "cpu_percent": 1.2, "memory_bytes": 227*1024*1024},
        {"pid": 20700, "ppid": 30832, "name": "msedge.exe", "cpu_percent": 3.8, "memory_bytes": 174*1024*1024},
        {"pid": 32964, "ppid": 20700, "name": "msedge.exe", "cpu_percent": 1.1, "memory_bytes": 162*1024*1024},
        {"pid": 30832, "ppid": 1264, "name": "explorer.exe", "cpu_percent": 0.8, "memory_bytes": 161*1024*1024},
        {"pid": 19092, "ppid": 30832, "name": "Grammarly.Desktop.exe", "cpu_percent": 0.5, "memory_bytes": 106*1024*1024},
    ]
    
    # Create demo processes for LAPTOP-DEMO
    demo_processes_laptop = [
        {"pid": 0, "ppid": 0, "name": "System Idle Process", "cpu_percent": 85.0, "memory_bytes": 0},
        {"pid": 4, "ppid": 0, "name": "System", "cpu_percent": 0.1, "memory_bytes": 2*1024*1024},
        {"pid": 500, "ppid": 4, "name": "services.exe", "cpu_percent": 0.3, "memory_bytes": 12*1024*1024},
        {"pid": 1200, "ppid": 500, "name": "chrome.exe", "cpu_percent": 5.2, "memory_bytes": 350*1024*1024},
        {"pid": 1201, "ppid": 1200, "name": "chrome.exe", "cpu_percent": 2.1, "memory_bytes": 180*1024*1024},
        {"pid": 1202, "ppid": 1200, "name": "chrome.exe", "cpu_percent": 1.8, "memory_bytes": 120*1024*1024},
        {"pid": 2000, "ppid": 500, "name": "code.exe", "cpu_percent": 3.5, "memory_bytes": 280*1024*1024},
        {"pid": 2001, "ppid": 2000, "name": "code.exe", "cpu_percent": 1.2, "memory_bytes": 95*1024*1024},
        {"pid": 3000, "ppid": 500, "name": "python.exe", "cpu_percent": 0.8, "memory_bytes": 45*1024*1024},
        {"pid": 4000, "ppid": 500, "name": "notepad.exe", "cpu_percent": 0.1, "memory_bytes": 8*1024*1024},
    ]
    
    # Insert processes for Dell
    for proc_data in demo_processes_dell:
        Process.objects.create(
            snapshot=snapshot1,
            pid=proc_data["pid"],
            ppid=proc_data["ppid"],
            name=proc_data["name"],
            cpu_percent=proc_data["cpu_percent"],
            memory_bytes=proc_data["memory_bytes"]
        )
    
    # Insert processes for LAPTOP-DEMO
    for proc_data in demo_processes_laptop:
        Process.objects.create(
            snapshot=snapshot2,
            pid=proc_data["pid"],
            ppid=proc_data["ppid"],
            name=proc_data["name"],
            cpu_percent=proc_data["cpu_percent"],
            memory_bytes=proc_data["memory_bytes"]
        )
    
    print(f"✅ Demo data loaded successfully!")
    print(f"   • Created 2 agents: Dell, LAPTOP-DEMO")
    print(f"   • Created 2 snapshots with system information")
    print(f"   • Created {len(demo_processes_dell)} processes for Dell")
    print(f"   • Created {len(demo_processes_laptop)} processes for LAPTOP-DEMO")
    print(f"   • Web interface should now show data at http://127.0.0.1:8000")

if __name__ == "__main__":
    load_demo_data()