@echo off
rem Double-click to install the mod. It needs Python 3 from https://www.python.org/downloads/
cd /d "%~dp0"
if not exist mod\install.py goto unpack
where py >nul 2>nul && goto launcher
where python >nul 2>nul && goto python
echo Python 3 is not installed. Get it from https://www.python.org/downloads/ and run this again.
goto end
:launcher
py -3 mod\install.py %*
goto end
:python
python mod\install.py %*
goto end
:unpack
echo Extract the whole ZIP file first, then run this from the extracted folder.
:end
pause
