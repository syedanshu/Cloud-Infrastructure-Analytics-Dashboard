
# Cloud Infrastructure Analytics Dashboard

A lightweight cloud monitoring dashboard built as a simple full-stack project for showcasing infrastructure metrics and UI design. The app includes a Flask API that serves mock cloud resource metrics and a frontend dashboard that visualizes them.

## Features
- Live cloud resource metrics simulation
- CPU, memory, storage, and network monitoring
- Availability and instance overview
- CORS-enabled Flask backend for frontend access
- Simple browser-based dashboard
- Easy to extend for AWS, Azure, or GCP integrations

## Project Structure
- backend/app.py - Flask API for metrics
- frontend/index.html - Dashboard UI
- backend/requirements.txt - Python dependencies

## Prerequisites
- Python 3.9+
- A web browser

## Run the Project

### 1. Start the backend
From the backend folder:

```bash
cd backend
pip install -r requirements.txt
python app.py
```

The API will run at:
- http://localhost:5000/api/metrics

### 2. Open the frontend
Open the file below in your browser:

```bash
frontend/index.html
```

You can also serve it locally with a simple static server if preferred:

```bash
cd frontend
python -m http.server 8000
```

Then open:
- http://localhost:8000

## Example API Response

```json
{
  "cpu": 74,
  "memory": 63,
  "storage": 55,
  "network": 41,
  "availability": 99,
  "instances": 4,
  "updated_at": "2026-08-31T12:00:00Z"
}
```

## Notes
This project is intended as a mock dashboard for demonstration and portfolio use. It can be expanded with real cloud provider APIs and authentication in the future.
