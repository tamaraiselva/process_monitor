
import sys
import os
sys.path.append('agent')

from agent import collect_system_info, collect_processes, build_payload
import json

def test_agent():
    print("Testing agent functionality...")

    print("\n=== System Information ===")
    try:
        system_info = collect_system_info()
        for key, value in system_info.items():
            print(f"{key}: {value}")
    except Exception as e:
        print(f"Error collecting system info: {e}")

    print("\n=== Process Information ===")
    try:
        processes = collect_processes()
        print(f"Found {len(processes)} processes")
        # Show first 5 processes
        for i, proc in enumerate(processes[:5]):
            print(f"  {proc['name']} (PID: {proc['pid']}, CPU: {proc['cpu_percent']}%, Memory: {proc['memory_bytes']/1024/1024:.1f}MB)")
    except Exception as e:
        print(f"Error collecting processes: {e}")
    
    # Test payload building
    print("\n=== Full Payload ===")
    try:
        payload = build_payload("TestHost")
        print(f"Payload size: {len(json.dumps(payload))} bytes")
        print(f"System info keys: {list(payload['system_info'].keys())}")
        print(f"Process count: {len(payload['processes'])}")
    except Exception as e:
        print(f"Error building payload: {e}")

if __name__ == "__main__":
    test_agent()