import os
from datetime import datetime
from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.conf import settings

class Command(BaseCommand):
    help = 'Backs up the database to a JSON file in the backups directory'

    def handle(self, *args, **options):
        # Create backups directory if it doesn't exist
        backup_dir = os.path.join(settings.BASE_DIR, 'backups')
        if not os.path.exists(backup_dir):
            os.makedirs(backup_dir)
            self.stdout.write(self.style.SUCCESS(f'Created backup directory: {backup_dir}'))

        # Generate filename with timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = f'backup_{timestamp}.json'
        filepath = os.path.join(backup_dir, filename)

        # Create the backup
        self.stdout.write(f'Starting backup to {filepath}...')
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                call_command('dumpdata', indent=2, stdout=f)
            
            self.stdout.write(self.style.SUCCESS(f'Successfully backed up database to {filepath}'))

            # Rotation Logic: Keep only last 50 backups
            files = sorted(
                [os.path.join(backup_dir, f) for f in os.listdir(backup_dir) if f.endswith('.json')],
                key=os.path.getmtime
            )
            
            if len(files) > 50:
                files_to_delete = files[:-50]
                for f in files_to_delete:
                    os.remove(f)
                    self.stdout.write(self.style.WARNING(f'Deleted old backup: {f}'))
                    
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error creating backup: {str(e)}'))
