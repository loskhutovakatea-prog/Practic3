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
%PY% src\main.py examples\task.csv build\task.bin || goto end
%PY% src\interpreter.py build\task.bin build\task.csv 100 106 || goto end
%PY% src\main.py examples\example1.csv build\example1.bin || goto end
%PY% src\interpreter.py build\example1.bin build\example1.csv 300 306 || goto end
%PY% src\main.py examples\example2.csv build\example2.bin || goto end
%PY% src\interpreter.py build\example2.bin build\example2.csv 400 406 || goto end
%PY% src\main.py examples\example3.csv build\example3.bin || goto end
%PY% src\interpreter.py build\example3.bin build\example3.csv 500 506 || goto end
:end
pause
