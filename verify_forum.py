"""Exercise the archived Django project using disposable in-memory data."""
import os
import secrets
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "forum"))
os.environ.update(
    DJANGO_SETTINGS_MODULE="portal.settings", SECRET_KEY=secrets.token_urlsafe(48),
    DEBUG="True", NAME_DB=":memory:", SUPER_USER="demo", EMAIL="demo@example.invalid"
)

import django
from PIL import Image
from django.conf import settings

# django-stdimage 5.3 uses the previous Pillow name for Lanczos filtering.
if not hasattr(Image, "ANTIALIAS"):
    Image.ANTIALIAS = Image.Resampling.LANCZOS

settings.DATABASES["default"]["NAME"] = ":memory:"
settings.ALLOWED_HOSTS = ["testserver"]
settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
django.setup()

from django.core.management import call_command
from django.test import Client
from accounts.models import CustomUser
from post.models import Category, Post, SocialComment

call_command("check")
call_command("migrate", interactive=False, verbosity=0)
user = CustomUser.objects.create_user(
    email="reader@example.invalid", user_name="reader", is_active=True,
    is_staff=False, type_user="us"
)
topic = Category.objects.create(name="Teamwork")
post = Post.objects.create(author=user, title="Shift handover", desc="Demo topic",
                           category=topic, is_activate=True)
client = Client()
client.force_login(user)
page = client.get("/", {"title": "handover"})
assert page.status_code == 200 and b"Shift handover" in page.content
assert b"Shift handover" not in client.get("/", {"title": "unrelated"}).content
url = f"/post-detail/{post.pk}/"
assert client.get(url).status_code == 200
response = client.post(url, {"comment": "Demo reply"})
assert response.status_code in (200, 302)
assert SocialComment.objects.filter(post=post, author=user, comment="Demo reply").exists()
assert b"Demo reply" in client.get(url).content
print("Passed migrations, search, thread display and comment submission.")
