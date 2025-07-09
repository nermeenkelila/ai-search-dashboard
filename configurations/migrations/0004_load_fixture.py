
from django.db import migrations

def load_fixture(apps, schema_editor):
    from django.core.management import call_command
    call_command('loaddata', '../fixtures/default_config.json', app_label='configurations')
    call_command('loaddata', '../fixtures/boostingrulesorder.json', app_label='configurations')

class Migration(migrations.Migration):
    dependencies = [('configurations', '0003_config_is_enabled_autocomplete_boostingrulesorder')]
    operations = [migrations.RunPython(load_fixture)]