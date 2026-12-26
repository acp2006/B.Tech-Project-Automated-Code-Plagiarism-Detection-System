@echo off
title Veritas Frontend UI (Port 5173)
echo ========================================================
echo   Starting Veritas Frontend UI (React + Vite)
echo   Local URL: http://localhost:5173
echo ========================================================
cd /d "%~dp0frontend"
npm run dev
pause
