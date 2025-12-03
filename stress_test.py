import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'maintenance_control.settings')
django.setup()

from core.models import Truck, MaintenancePlan, MaintenanceLog

def run_stress_test():
    print("Iniciando prueba de carga...")
    
    # Create dummy trucks
    trucks = []
    for i in range(10):
        plate = f"TEST-{i:03d}"
        truck, created = Truck.objects.get_or_create(plate=plate, defaults={'model': f"Modelo Test {i}"})
        trucks.append(truck)
    print(f"10 Camiones de prueba listos.")

    # Create dummy plans
    plans = []
    for truck in trucks:
        plan, created = MaintenancePlan.objects.get_or_create(
            truck=truck, 
            name="Mantenimiento General", 
            defaults={'interval_days': 30}
        )
        plans.append(plan)
    print(f"10 Planes de prueba listos.")

    # Create 10,000 logs
    logs_to_create = []
    start_date = timezone.now().date() - timedelta(days=365*2) # 2 years ago
    
    print("Generando 10,000 registros...")
    for i in range(10000):
        plan = random.choice(plans)
        random_days = random.randint(0, 730)
        log_date = start_date + timedelta(days=random_days)
        
        logs_to_create.append(MaintenanceLog(
            plan=plan,
            date=log_date,
            notes=f"Nota de prueba carga {i}"
        ))
    
    MaintenanceLog.objects.bulk_create(logs_to_create)
    print("¡10,000 registros insertados correctamente!")
    print(f"Total de registros en BD: {MaintenanceLog.objects.count()}")

if __name__ == '__main__':
    run_stress_test()
