@echo off
title AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR
echo =======================================================================
echo   AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR
echo   Starting Backend and Frontend in separate windows...
echo =======================================================================
echo.

cd /d "%~dp0"
start "Veritas Backend API (Port 8005)" run_backend.bat
echo [1/2] Waiting for backend to initialize on port 8005...
timeout /t 4 /nobreak >nul

start "Veritas Frontend UI (Port 5173)" run_frontend.bat
echo [2/2] Frontend starting on port 5173...
timeout /t 3 /nobreak >nul

echo.
echo =======================================================================
echo   SYSTEM LAUNCHED SUCCESSFULLY!
echo   -------------------------------------------------------------------
echo   Frontend Dashboard:  http://localhost:5173
echo   Backend REST API:    http://127.0.0.1:8005
echo   Interactive Swagger: http://127.0.0.1:8005/docs
echo.
echo   DEFAULT FACULTY LOGIN CREDENTIALS:
echo   - Email:    faculty@vit.ac.in
echo   - Password: faculty123
echo.
echo   DEFAULT ADMIN LOGIN CREDENTIALS:
echo   - Email:    admin@vit.ac.in
echo   - Password: admin123
echo =======================================================================
echo.
echo Opening browser to http://localhost:5173 ...
start http://localhost:5173
