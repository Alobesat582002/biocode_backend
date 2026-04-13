import django
import os, sys
sys.path.append('c:\\Users\\Lenovo\\Desktop\\BIO_CODE_WORKSPACE\\biocode_backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()
from users.models import User, PatientProfile
for p in PatientProfile.objects.all():
    print(p.user.username, p.profile_picture)
