from django.db import models
from django.utils import timezone

class Truck(models.Model):
    plate = models.CharField(max_length=20, unique=True, verbose_name="Patente")
    model = models.CharField(max_length=100, verbose_name="Modelo")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Camión"
        verbose_name_plural = "Camiones"

    def __str__(self):
        return f"{self.plate} - {self.model}"

class MaintenancePlan(models.Model):
    truck = models.ForeignKey(Truck, on_delete=models.CASCADE, related_name="maintenance_plans", verbose_name="Camión")
    name = models.CharField(max_length=100, verbose_name="Nombre del Plan")
    interval_days = models.PositiveIntegerField(verbose_name="Intervalo (Días)", help_text="Cada cuántos días se debe realizar")
    is_low_level = models.BooleanField(default=False, verbose_name="Mantenimiento Rápido", help_text="Si se marca, aparecerá un botón de 'Check Rápido' en el dashboard.")

    class Meta:
        verbose_name = "Plan de Mantenimiento"
        verbose_name_plural = "Planes de Mantenimiento"

    def __str__(self):
        return f"{self.name} ({self.truck.plate})"

class MaintenanceLog(models.Model):
    plan = models.ForeignKey(MaintenancePlan, on_delete=models.CASCADE, related_name="logs", verbose_name="Plan")
    date = models.DateField(default=timezone.now, verbose_name="Fecha Realizada")
    notes = models.TextField(blank=True, verbose_name="Notas")

    class Meta:
        verbose_name = "Registro de Mantenimiento"
        verbose_name_plural = "Registros de Mantenimiento"
        permissions = [
            ("can_generate_report", "Puede generar reportes PDF"),
        ]
        ordering = ['-date']

    def __str__(self):
        return f"{self.plan.truck.plate} - {self.plan.name} ({self.date})"
