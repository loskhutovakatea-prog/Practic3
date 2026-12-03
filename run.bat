@echo off
cd /d "%~dp0"
set PYTHONPATH=src
set PYTHONDONTWRITEBYTECODE=1
set PY=python
where py >nul 2>nul && set PY=py
%PY% -m unittest discover -s tests -v || goto end
%PY% src\main.py examples\spec_test.csv build\spec.bin --test || goto end
:end
pause
