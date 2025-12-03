import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maintenance_control.settings')
django.setup()

from django.contrib.auth.models import Permission

def translate_permissions():
    translations = {
        'Can add': 'Puede agregar',
        'Can change': 'Puede modificar',
        'Can delete': 'Puede eliminar',
        'Can view': 'Puede ver',
        'log entry': 'entrada de registro',
        'group': 'grupo',
        'permission': 'permiso',
        'user': 'usuario',
        'content type': 'tipo de contenido',
        'session': 'sesión',
        'Camión': 'camión',
        'Plan de Mantenimiento': 'plan de mantenimiento',
        'Registro de Mantenimiento': 'registro de mantenimiento',
    }

    permissions = Permission.objects.all()
    count = 0
    
    for perm in permissions:
        name = perm.name
        new_name = name
        
        # Translate actions
        if name.startswith('Can add'):
            new_name = name.replace('Can add', 'Puede agregar')
        elif name.startswith('Can change'):
            new_name = name.replace('Can change', 'Puede modificar')
        elif name.startswith('Can delete'):
            new_name = name.replace('Can delete', 'Puede eliminar')
        elif name.startswith('Can view'):
            new_name = name.replace('Can view', 'Puede ver')
            
        # Translate model names
        for eng, esp in translations.items():
            if eng in new_name:
                new_name = new_name.replace(eng, esp)
            
        if new_name != name:
            perm.name = new_name
            perm.save()
            count += 1
            print(f"Translated: {name} -> {new_name}")

    print(f"Total permissions translated: {count}")

if __name__ == '__main__':
    translate_permissions()
