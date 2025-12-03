from django.contrib import admin
from .models import Truck, MaintenancePlan, MaintenanceLog

admin.site.site_header = "Administración del Mantenimiento"
admin.site.site_title = "Mantenimiento"
admin.site.index_title = "Bienvenido al Sistema de Mantenimiento"

@admin.register(Truck)
class TruckAdmin(admin.ModelAdmin):
    list_display = ('plate', 'model')
    search_fields = ('plate', 'model')

@admin.register(MaintenancePlan)
class MaintenancePlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'truck', 'interval_days')
    list_filter = ('truck',)
    search_fields = ('name', 'truck__plate')

@admin.register(MaintenanceLog)
class MaintenanceLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_truck', 'get_plan_name', 'date')
    list_filter = ('plan__truck', 'date')
    search_fields = ('id', 'plan__truck__plate', 'plan__name')

    def get_truck(self, obj):
        return obj.plan.truck.plate
    get_truck.short_description = 'Camión'

    def get_plan_name(self, obj):
        return obj.plan.name
    get_plan_name.short_description = 'Plan'
