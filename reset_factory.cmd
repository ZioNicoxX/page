@echo off
echo ==========================================
echo      REINICIANDO SISTEMA DE FABRICA
echo ==========================================

echo 1. Eliminando base de datos...
if exist db.sqlite3 del db.sqlite3

echo 2. Eliminando migraciones...
if exist core\migrations\0*.py del core\migrations\0*.py

echo 3. Creando nuevas migraciones...
python manage.py makemigrations core

echo 4. Aplicando migraciones...
python manage.py migrate

echo 5. Creando superusuario (admin/admin)...
python setup_admin.py

echo 6. Traduciendo permisos...
python translate_permissions.py

echo ==========================================
echo      SISTEMA REINICIADO CORRECTAMENTE
echo ==========================================
pause
