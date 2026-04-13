import requests
import json

# Replace with an actual test user if needed, but since it's just to test the server error, we can create one or test with basic auth if feasible.
# Wait, let's just make a file upload simulation to the endpoint without valid auth to see if it even reaches Cloudinary, 
# but auth is required. Is there any exception happening before auth? No.
# To be safer, I can import Django settings and call the service directly.
import os
import sys

# Setup Django environment
sys.path.append('c:\\Users\\Lenovo\\Desktop\\BIO_CODE_WORKSPACE\\biocode_backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

import django
django.setup()

from users.services.file_service import FileService

try:
    with open(__file__, 'rb') as f:
        url = FileService.upload_image(f, folder_name="test")
        print("Upload successful:", url)
except Exception as e:
    import traceback
    traceback.print_exc()
