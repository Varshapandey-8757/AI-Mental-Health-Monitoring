#!/usr/bin/env python
"""
Start both FastAPI backend and HTTP frontend server in one process using threading
"""
import sys
import threading
import subprocess
import time
import os
from pathlib import Path

def run_backend():
    """Start FastAPI backend server on port 8000"""
    print("🚀 Starting Backend API on http://127.0.0.1:8000")
    subprocess.run([sys.executable, "-m", "uvicorn", "main:app", "--reload", "--port", "8000"])

def run_frontend():
    """Start HTTP frontend server on port 8001"""
    print("🌐 Starting Frontend on http://127.0.0.1:8001")
    subprocess.run([sys.executable, "-m", "http.server", "8001"])

if __name__ == "__main__":
    print("=" * 60)
    print("🎯 Mental Health Prediction System - Full Stack Startup")
    print("=" * 60)
    print("\n✅ Database: SQLite (mental_health.db)")
    print("✅ Backend API: http://127.0.0.1:8000")
    print("✅ API Docs: http://127.0.0.1:8000/docs")
    print("✅ Frontend: http://127.0.0.1:8001/mental_health_predictor.html")
    print("\n" + "=" * 60)
    
    # Create database directory if it doesn't exist
    os.makedirs(".", exist_ok=True)
    
    # Start backend in a separate thread
    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()
    
    # Give backend time to start
    time.sleep(3)
    
    # Start frontend in main thread
    run_frontend()
