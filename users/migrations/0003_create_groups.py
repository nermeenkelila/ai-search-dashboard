from django.db import migrations
from django.contrib.auth.models import Group

def create_groups(apps, schema_editor):
    Group.objects.create(
        id=1,
        name='SUPER_ADMIN'
    )
    Group.objects.create(
        id=2,
        name='SEARCH_ANALYST'
    )
    Group.objects.create(
        id=3,
        name='SEARCH_MANAGER'
    )

class Migration(migrations.Migration):
    dependencies = [('users', '0002_create_superuser')]

    operations = [
        migrations.RunPython(create_groups),
    ]