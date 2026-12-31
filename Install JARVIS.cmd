@echo off
cd /d "%~dp0"
uv sync --extra desktop --extra voice --extra ultron-desktop --extra browser || goto fail
cd frontend
call npx -y npm@11.19.0 install || goto fail
cd ..
".venv\Scripts\python.exe" make_jarvis.py || goto fail
call "Start Ultron.cmd"
exit /b 0
:fail
echo Install failed. Take a screenshot of this window.
pause
