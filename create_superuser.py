import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eurostar_project.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Delete existing user if present
if User.objects.filter(username='qianwu').exists():
    User.objects.get(username='qianwu').delete()

# Create superuser
User.objects.create_superuser('qianwu', 'admin@example.com', 'Lily.1667')

