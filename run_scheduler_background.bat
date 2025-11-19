@echo off

REM Diablo 2 Terror Zone Scheduler
REM This batch file runs the scheduler in background mode

cd /d "%~dp0"

echo ====================================
echo Diablo 2 TZ Scheduler
====================================
echo Starting scheduler...
echo Program will run in background without a window
echo Logs will be saved to scheduler.log
echo To stop the program, end pythonw.exe process in Task Manager
echo ====================================

REM Use pythonw.exe to run without window
pythonw scheduler.py

echo Scheduler started successfully!
echo Press any key to continue...
pause > nul