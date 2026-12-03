@echo off
cd /d "%~dp0"
set PYTHONPATH=src
set PYTHONDONTWRITEBYTECODE=1
set PY=python
where py >nul 2>nul && set PY=py
%PY% -m unittest discover -s tests -v || goto end
%PY% src\main.py examples\spec_test.csv build\spec.bin --test || goto end
%PY% src\main.py examples\copy_array.csv build\copy.bin || goto end
%PY% src\interpreter.py build\copy.bin build\copy.csv 200 204 || goto end
%PY% src\main.py examples\ne_demo.csv build\ne.bin || goto end
%PY% src\interpreter.py build\ne.bin build\ne.csv 20 21 || goto end
:end
pause
