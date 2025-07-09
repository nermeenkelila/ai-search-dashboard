
from django.core.management.base import BaseCommand

from integrations.Services.SourceCodeIntegration import SourceCodeIntegration
from injector import inject

class Command(BaseCommand):
    help = 'Sync Source codes from AI search'

    @inject
    def __init__(self, integrationService: SourceCodeIntegration, *args, **options):
        super().__init__(*args, **options)
        self.integrationService = integrationService

    def handle(self, *args, **options):
        response, status_code = self.integrationService.sync()
        if status_code == 200:
            self.stdout.write(self.style.SUCCESS('Daily task completed'))