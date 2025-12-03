@echo off
cd /d "%~dp0"
echo Iniciando copia de seguridad...
python manage.py backup_db
echo.
echo Copia de seguridad completada.
pause
