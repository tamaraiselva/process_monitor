import json
import sys
import os
sys.path.append('agent')

from agent import collect_system_info, collect_processes, build_payload

def create_demo_data():
    payload = build_payload("Dell")

    print("=" * 60)
    print("SYSTEM MONITOR DASHBOARD - DEMO DATA")
    print("=" * 60)
    
    print(f"\n🖥️  COMPUTER: {payload['hostname']}")
    print(f"📅 CAPTURED AT: {payload['captured_at']}")
    
    print("\n" + "=" * 40)
    print("SYSTEM DETAILS TAB")
    print("=" * 40)
    
    sys_info = payload['system_info']
    
    print(f"""
💻 System Information:
   • Hostname: {sys_info['hostname']}
   • Operating System: {sys_info['operating_system']}
   • Last Updated: {payload['captured_at']}

🔧 Processor:
   • Processor: {sys_info['processor']}
   • CPU Cores: {sys_info['cpu_count']}
   • CPU Frequency: {sys_info['cpu_frequency_mhz']:.0f} MHz
   • CPU Usage: {sys_info['cpu_usage_percent']:.1f}%

🧠 Memory:
   • Total Memory: {sys_info['total_memory_gb']:.2f} GB
   • Available Memory: {sys_info['available_memory_gb']:.2f} GB
   • Memory Usage: {sys_info['memory_usage_percent']:.1f}%

💾 Storage:
   • Total Storage: {sys_info['total_storage_gb']:.2f} GB
   • Used Storage: {sys_info['used_storage_gb']:.2f} GB
   • Free Storage: {sys_info['free_storage_gb']:.2f} GB
    """)
    
    print("\n" + "=" * 40)
    print("PROCESS DETAILS TAB")
    print("=" * 40)
    
    processes = payload['processes']
    print(f"\n📊 Found {len(processes)} running processes")
    print("\nTop 20 processes by memory usage:")
    print("-" * 80)
    print(f"{'NAME':<25} {'PID':<8} {'PPID':<8} {'CPU%':<8} {'MEMORY(MB)':<12}")
    print("-" * 80)

    sorted_processes = sorted(processes, key=lambda x: x['memory_bytes'], reverse=True)[:20]
    
    for proc in sorted_processes:
        name = proc['name'][:24]
        pid = proc['pid']
        ppid = proc['ppid']
        cpu = proc['cpu_percent']
        memory_mb = proc['memory_bytes'] / (1024 * 1024)
        
        print(f"{name:<25} {pid:<8} {ppid:<8} {cpu:<8.1f} {memory_mb:<12.1f}")
    
    print("\n" + "=" * 60)
    print("PROCESS TREE STRUCTURE (Sample)")
    print("=" * 60)

    by_ppid = {}
    for proc in processes:
        ppid = proc['ppid']
        if ppid not in by_ppid:
            by_ppid[ppid] = []
        by_ppid[ppid].append(proc)
    
    def show_tree(ppid, depth=0, max_depth=3):
        if depth > max_depth:
            return
        
        children = by_ppid.get(ppid, [])[:5]
        for child in children:
            indent = "  " * depth
            arrow = "▶ " if by_ppid.get(child['pid']) else "• "
            memory_mb = child['memory_bytes'] / (1024 * 1024)
            print(f"{indent}{arrow}{child['name']} (PID: {child['pid']}, CPU: {child['cpu_percent']:.1f}%, Mem: {memory_mb:.1f}MB)")
            
            if by_ppid.get(child['pid']) and depth < max_depth:
                show_tree(child['pid'], depth + 1, max_depth)
    
    print("\nSystem processes and their children:")
    show_tree(0)
    show_tree(4)

    print(f"\n{'='*60}")
    print("✅ DEMO COMPLETE - System is collecting and processing data successfully!")
    print(f"{'='*60}")
    
    return payload

if __name__ == "__main__":
    create_demo_data()