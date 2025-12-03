from django.shortcuts import render, redirect, get_object_or_404
from .models import Truck, MaintenancePlan, MaintenanceLog
from datetime import date, timedelta, datetime
from django.utils import timezone
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.contrib.auth.decorators import permission_required, login_required
from django.contrib import messages
from django.core.management import call_command
import os
from django.conf import settings

def dashboard(request):
    trucks = Truck.objects.all()
    
    alerts = []
    
    for truck in trucks:
        # Get plans specifically for this truck
        plans = truck.maintenance_plans.all()
        
        for plan in plans:
            # Get last log for this specific plan
            last_log = MaintenanceLog.objects.filter(plan=plan).order_by('-date').first()
            
            is_due = False
            reason = []
            
            if last_log:
                # Check Time (Days)
                days_diff = (date.today() - last_log.date).days
                
                if days_diff >= plan.interval_days:
                    is_due = True
                    overdue = days_diff - plan.interval_days
                    if overdue == 0:
                        reason.append("Vence hoy")
                    else:
                        reason.append(f"Vencido por {overdue} días")
            else:
                # Never done!
                is_due = True
                reason.append("Nunca realizado")
            
            if is_due:
                alerts.append({
                    'truck': truck,
                    'plan': plan,
                    'reason': ", ".join(reason)
                })

    context = {
        'alerts': alerts,
        'trucks_count': trucks.count(),
    }
    return render(request, 'core/dashboard.html', context)

@permission_required('core.can_generate_report', raise_exception=True)
def generate_pdf_report(request):
    days = request.GET.get('days', '7')
    
    if days == 'all':
        logs = MaintenanceLog.objects.all().order_by('-date')
        title = "Reporte Completo de Mantenimientos"
    else:
        try:
            days = int(days)
        except ValueError:
            days = 7
        
        start_date = timezone.now().date() - timedelta(days=days)
        logs = MaintenanceLog.objects.filter(date__gte=start_date).order_by('-date')
        title = f"Reporte de Mantenimientos (Últimos {days} días)"

    template_path = 'core/report_pdf.html'
    context = {'logs': logs, 'title': title, 'generated_at': timezone.now()}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="reporte_mantenimiento.pdf"'
    
    template = get_template(template_path)
    html = template.render(context)
    
    pisa_status = pisa.CreatePDF(html, dest=response)
    
    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    return response

@login_required
def quick_check_log(request, plan_id):
    plan = get_object_or_404(MaintenancePlan, id=plan_id)
    if not plan.is_low_level:
        messages.error(request, "Este plan no permite registro rápido.")
        return redirect('dashboard')
    
    MaintenanceLog.objects.create(
        plan=plan,
        date=timezone.now().date(),
        notes="Check Rápido (Registrado desde Dashboard)"
    )
    messages.success(request, f"¡Check rápido registrado para {plan.truck.plate} - {plan.name}!")
    return redirect('dashboard')

@login_required
def register_log_modal(request):
    if request.method == 'POST':
        plan_id = request.POST.get('plan_id')
        date_str = request.POST.get('date')
        notes = request.POST.get('notes')
        
        plan = get_object_or_404(MaintenancePlan, id=plan_id)
        
        MaintenanceLog.objects.create(
            plan=plan,
            date=date_str if date_str else timezone.now().date(),
            notes=notes
        )
        messages.success(request, f"Mantenimiento registrado correctamente para {plan.truck.plate}.")
    return redirect('dashboard')

@login_required
@permission_required('is_superuser', raise_exception=True)
def restore_backup_view(request):
    backup_dir = os.path.join(settings.BASE_DIR, 'backups')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        filename = request.POST.get('filename')
        filepath = os.path.join(backup_dir, filename)
        
        if os.path.exists(filepath):
            try:
                if action == 'delete':
                    os.remove(filepath)
                    messages.success(request, f"Backup {filename} eliminado correctamente.")
                elif action == 'restore':
                    # Flush database (clear all data)
                    call_command('flush', interactive=False)
                    # Load data from backup
                    call_command('loaddata', filepath)
                    messages.success(request, f"Base de datos restaurada desde {filename}")
            except Exception as e:
                messages.error(request, f"Error al procesar: {str(e)}")
        else:
            messages.error(request, "El archivo de backup no existe.")
        return redirect('restore_backup_view')

    # List backups
    backups = []
    if os.path.exists(backup_dir):
        files = sorted(
            [f for f in os.listdir(backup_dir) if f.endswith('.json')],
            key=lambda x: os.path.getmtime(os.path.join(backup_dir, x)),
            reverse=True
        )
        for f in files:
            filepath = os.path.join(backup_dir, f)
            size = os.path.getsize(filepath) / 1024 # KB
            timestamp = datetime.fromtimestamp(os.path.getmtime(filepath))
            backups.append({
                'name': f,
                'size': f"{size:.2f} KB",
                'date': timestamp
            })

    return render(request, 'admin/restore_backup.html', {'backups': backups})
