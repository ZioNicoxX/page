@echo off
echo ==========================================
echo      INICIANDO SISTEMA DE MANTENIMIENTO
echo ==========================================

echo Abriendo navegador...
start http://127.0.0.1:8000/

echo Iniciando servidor...
python manage.py runserver
pause
