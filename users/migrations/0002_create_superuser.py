from django.db import migrations
from users.models import CustomUser

def create_superuser(apps, schema_editor):
    CustomUser.objects.create_superuser(
        username='admin',
        email='nermeen.mohamed@robustastudio.com',
        password='Admin@123'
    )

class Migration(migrations.Migration):
    dependencies = [('users', '0001_initial')]

    operations = [
        migrations.RunPython(create_superuser),
    ]