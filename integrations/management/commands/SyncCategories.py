
from django.core.management.base import BaseCommand
from injector import inject
from integrations.Services.CategoryIntegration import CategoryIntegration

class Command(BaseCommand):
    help = 'Sync Categories from AI search'

    @inject
    def __init__(self, integrationService: CategoryIntegration, *args, **options):
        super().__init__(*args, **options)
        self.integrationService = integrationService

    def handle(self, *args, **options):
        response, status_code = self.integrationService.sync()
        if status_code == 200:
            self.stdout.write(self.style.SUCCESS('Daily task completed'))