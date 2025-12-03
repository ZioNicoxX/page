from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('reporte-pdf/', views.generate_pdf_report, name='generate_pdf_report'),
    path('quick-check/<int:plan_id>/', views.quick_check_log, name='quick_check_log'),
    path('register-log-modal/', views.register_log_modal, name='register_log_modal'),
    path('maintenance/restore-backup/', views.restore_backup_view, name='restore_backup_view'),
]
