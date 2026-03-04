import os
import django

# This must match the folder name containing settings.py
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_project.settings')
django.setup()