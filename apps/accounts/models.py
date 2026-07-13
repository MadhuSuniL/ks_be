from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Custom user model.
    Currently identical to Django's AbstractUser.
    Future profile and preference fields will be added here.
    """
    pass