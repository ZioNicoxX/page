import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maintenance_control.settings')
django.setup()

from django.contrib.auth.models import User

username = 'trabajador1'

try:
    user = User.objects.get(username=username)
    print(f"Usuario encontrado: {user.username}")
    print(f"¿Es activo?: {user.is_active}")
    print(f"¿Es staff (puede entrar al admin)?: {user.is_staff}")
    print(f"¿Es superusuario?: {user.is_superuser}")
    
    if not user.is_staff:
        print("DETECTADO: El usuario no tiene permiso de Staff.")
        print("Activando permiso de Staff...")
        user.is_staff = True
        user.save()
        print("¡Permiso activado! Ahora debería poder entrar.")
    else:
        print("El usuario ya tiene permisos de Staff. Si falla, verifica la contraseña.")

except User.DoesNotExist:
    print(f"Error: El usuario '{username}' no existe.")
