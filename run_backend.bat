@echo off
title Veritas Backend API (Port 8005)
echo ========================================================
echo   Starting Veritas Backend API (FastAPI)
echo   Endpoint: http://127.0.0.1:8005
echo   Docs:     http://127.0.0.1:8005/docs
echo ========================================================
cd /d "%~dp0backend"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8005 --reload
pause
