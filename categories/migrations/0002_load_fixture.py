
from django.db import migrations

def load_fixture(apps, schema_editor):
    from django.core.management import call_command
    call_command('loaddata', '../fixtures/categories.json', app_label='categories')

class Migration(migrations.Migration):
    dependencies = [('categories', '0001_initial')]
    # operations = [migrations.RunPython(load_fixture)]