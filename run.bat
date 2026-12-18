@echo off
cd /d "%~dp0"
call C:\ProgramData\anaconda3\Scripts\activate.bat mcp-env
set PYTHONPATH=.
python -u -m src.server
