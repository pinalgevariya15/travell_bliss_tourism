import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "travell_bliss_site.settings")
django.setup()

from django.contrib.auth.models import User

username = "admin"
password = "adminpassword"
email = "admin@example.com"

if not User.objects.filter(username=username).exists():
    print(f"Creating superuser: {username}")
    User.objects.create_superuser(username, email, password)
    print(f"Superuser created.\nUsername: {username}\nPassword: {password}")
else:
    print(f"Superuser '{username}' already exists.")
    # reset password to ensure we know it
    u = User.objects.get(username=username)
    u.set_password(password)
    u.save()
    print(f"Password reset for '{username}' to '{password}'")
