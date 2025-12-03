from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.management import call_command
from .models import MaintenanceLog
import threading

@receiver(post_save, sender=MaintenanceLog)
def auto_backup_on_log_save(sender, instance, created, **kwargs):
    if created:
        # Run backup in a separate thread to avoid blocking the request
        def run_backup():
            try:
                call_command('backup_db')
            except Exception as e:
                print(f"Error in auto-backup: {e}")
        
        threading.Thread(target=run_backup).start()
