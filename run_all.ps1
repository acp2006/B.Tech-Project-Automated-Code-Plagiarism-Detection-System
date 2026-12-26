# PowerShell Execution Script for Automated Code Plagiarism & Structural Defect Detector
$ErrorActionPreference = "Stop"

Write-Host "=======================================================================" -ForegroundColor Cyan
Write-Host "   AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR" -ForegroundColor Yellow
Write-Host "   Starting Veritas Full-Stack Platform..." -ForegroundColor Cyan
Write-Host "=======================================================================" -ForegroundColor Cyan

$rootDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# 1. Launch Backend
Write-Host "`n[1/2] Starting Backend API Server (Port 8005)..." -ForegroundColor Green
$backendCmd = "Set-Location '$rootDir\backend'; & '.\.venv\Scripts\python.exe' -m uvicorn app.main:app --host 127.0.0.1 --port 8005 --reload"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendCmd -WindowStyle Normal

Start-Sleep -Seconds 3

# 2. Launch Frontend
Write-Host "[2/2] Starting Frontend UI (Port 5173)..." -ForegroundColor Green
$frontendCmd = "Set-Location '$rootDir\frontend'; npm run dev"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd -WindowStyle Normal

Start-Sleep -Seconds 3

# 3. Summary & Launch Browser
Write-Host "`n=======================================================================" -ForegroundColor Cyan
Write-Host "   ALL SERVICES STARTED SUCCESSFULLY!" -ForegroundColor Green
Write-Host "   -------------------------------------------------------------------" -ForegroundColor DarkGray
Write-Host "   Frontend Application:  http://localhost:5173" -ForegroundColor White
Write-Host "   Backend REST API:      http://127.0.0.1:8005" -ForegroundColor White
Write-Host "   Interactive API Docs:  http://127.0.0.1:8005/docs" -ForegroundColor White
Write-Host "`n   DEFAULT FACULTY LOGIN:" -ForegroundColor Yellow
Write-Host "   Email:    faculty@vit.ac.in" -ForegroundColor White
Write-Host "   Password: faculty123" -ForegroundColor White
Write-Host "`n   DEFAULT ADMIN LOGIN:" -ForegroundColor Yellow
Write-Host "   Email:    admin@vit.ac.in" -ForegroundColor White
Write-Host "   Password: admin123" -ForegroundColor White
Write-Host "=======================================================================`n" -ForegroundColor Cyan

Start-Process "http://localhost:5173"
