# System Monitor Dashboard

A comprehensive full-stack system monitoring solution with Python agent, Django REST API backend, and modern web interface.

## 🎯 Features

### System Information Collection
- **Hardware Details**: CPU, Memory, Storage information
- **Operating System**: OS version and details  
- **Real-time Metrics**: CPU usage, memory usage, disk usage
- **Process Monitoring**: Complete process tree with parent-child relationships

### Web Dashboard
- **Multi-Computer Support**: Monitor multiple systems from one dashboard
- **Tabbed Interface**: System Details and Process Details tabs
- **Interactive Process Tree**: Expandable/collapsible process hierarchy
- **Real-time Updates**: Auto-refresh capabilities
- **Search & Filter**: Find processes by name or PID

### Agent Features
- **Cross-Platform**: Works on Windows, Linux, macOS
- **Lightweight**: Minimal resource usage
- **Configurable**: Adjustable collection intervals
- **Secure**: API key authentication
- **EXE Ready**: Can be compiled to standalone executable

## 🏗️ Architecture

```
┌─────────────────┐    HTTP/JSON    ┌─────────────────┐    SQLite    ┌─────────────────┐
│   Python Agent │ ──────────────► │ Django Backend  │ ──────────► │    Database     │
│                 │                 │                 │             │                 │
│ • System Info   │                 │ • REST API      │             │ • Agents        │
│ • Process Data  │                 │ • Authentication│             │ • Snapshots     │
│ • psutil        │                 │ • Data Storage  │             │ • Processes     │
└─────────────────┘                 └─────────────────┘             └─────────────────┘
                                              │
                                              │ HTTP/JSON
                                              ▼
                                    ┌─────────────────┐
                                    │  Web Interface  │
                                    │                 │
                                    │ • Dashboard     │
                                    │ • Process Tree  │
                                    │ • System Stats  │
                                    └─────────────────┘
```

## 🚀 Quick Start

### Option 1: Automated Demo
```bash
# Run the automated demo
start_demo.bat
```

### Option 2: Manual Setup

#### 1. Backend Setup
```bash
cd backend/monitor
python -m venv .venv
.venv\Scripts\activate.bat  # Windows
# source .venv/bin/activate  # Linux/Mac

pip install -r ../requirements.txt
python manage.py migrate
python manage.py create_agent --hostname YOUR_HOSTNAME
python manage.py runserver 127.0.0.1:8000
```

#### 2. Agent Setup
```bash
cd agent
python -m venv .venv
.venv\Scripts\activate.bat  # Windows

pip install -r requirements.txt
# Edit config.json with the API key from step 1
python agent.py
```

#### 3. Access Dashboard
Open http://127.0.0.1:8000 in your browser

## 📊 Demo Data

Run the demo script to see sample output:
```bash
python demo.py
```

This shows exactly what data the system collects:

### System Details Tab
- **System Information**: Hostname, OS, Last Updated
- **Processor**: CPU details, cores, frequency, usage
- **Memory**: Total, available, usage percentage  
- **Storage**: Total, used, free space

### Process Details Tab
- **Process List**: Name, PID, PPID, CPU%, Memory usage
- **Process Tree**: Hierarchical view with parent-child relationships
- **Search/Filter**: Find specific processes
- **Real-time Data**: Live process information

## 🔧 Configuration

### Agent Configuration (`agent/config.json`)
```json
{
  "backend_url": "http://127.0.0.1:8000/api/processes/ingest/",
  "api_key": "YOUR_API_KEY_HERE",
  "collect_interval_seconds": 30,
  "send_timeout_seconds": 10
}
```

- `collect_interval_seconds`: 0 = run once, >0 = continuous monitoring
- `api_key`: Generated when creating agent in Django admin

### Building Standalone EXE
```bash
cd agent
pip install pyinstaller
pyinstaller --onefile --noconsole agent.py
# EXE will be in dist/agent.exe
```

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/processes/ingest/` | Agent sends system data |
| GET | `/api/processes/latest/<hostname>/` | Get latest snapshot |
| GET | `/api/hosts/` | List all monitored computers |

### Sample API Request
```bash
curl -X POST http://127.0.0.1:8000/api/processes/ingest/ \
  -H "Content-Type: application/json" \
  -H "X-API-KEY: your-api-key" \
  -d '{
    "hostname": "COMPUTER-01",
    "captured_at": "2025-08-22T12:00:00Z",
    "system_info": {
      "operating_system": "Windows 11",
      "processor": "Intel Core i7",
      "cpu_count": 8,
      "total_memory_gb": 16.0,
      "cpu_usage_percent": 25.5
    },
    "processes": [
      {
        "pid": 1234,
        "ppid": 1,
        "name": "chrome.exe",
        "cpu_percent": 5.2,
        "memory_bytes": 104857600
      }
    ]
  }'
```

## 📁 Project Structure

```
process_monitor/
├── agent/                          # Python monitoring agent
│   ├── agent.py                   # Main agent script
│   ├── config.json                # Configuration file
│   ├── requirements.txt           # Python dependencies
│   └── .venv/                     # Virtual environment
├── backend/                        # Django backend
│   ├── monitor/                   # Django project
│   │   ├── manage.py             # Django management
│   │   ├── monitor/              # Project settings
│   │   │   ├── settings/base.py  # Django settings
│   │   │   ├── urls.py           # URL routing
│   │   │   └── wsgi.py           # WSGI config
│   │   ├── processes/            # Main Django app
│   │   │   ├── models.py         # Database models
│   │   │   ├── views.py          # API views
│   │   │   ├── admin.py          # Admin interface
│   │   │   └── management/       # Custom commands
│   │   └── templates/            # HTML templates
│   │       └── index.html        # Dashboard UI
│   └── requirements.txt          # Backend dependencies
├── demo.py                        # Demo script
├── test_agent.py                  # Agent testing
├── start_demo.bat                 # Windows demo launcher
└── README.md                      # This file
```

## 🎥 Demo Video

The system demonstrates:

1. **Agent Data Collection**: Real-time system and process information gathering
2. **Multi-Computer Dashboard**: Support for multiple monitored systems
3. **System Details Tab**: Comprehensive hardware and OS information
4. **Process Details Tab**: Interactive process tree with search
5. **Real-time Updates**: Live data refresh capabilities

## 🔒 Security Features

- **API Key Authentication**: Secure agent-to-backend communication
- **Input Validation**: Sanitized data processing
- **Error Handling**: Graceful failure management
- **CSRF Protection**: Django security middleware

## 🚀 Production Deployment

For production use:

1. **Database**: Switch to PostgreSQL in `settings/base.py`
2. **Security**: Set proper `SECRET_KEY` and `DEBUG=False`
3. **Web Server**: Use Gunicorn + Nginx
4. **SSL**: Enable HTTPS for secure communication
5. **Monitoring**: Add logging and monitoring

## 📝 License

This project is created for educational/demonstration purposes.
