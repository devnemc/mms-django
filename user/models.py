from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUserManager(BaseUserManager):

    def create_user(self, username, password, **extra_fields):
        if not username:
            raise ValueError('The Username must be set')
        username = self.normalize_email(username)
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, username, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        return self.create_user(username, password, **extra_fields)


class UserType(models.Model):
    name = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'user_type'


class UserTitle(models.Model):
    name = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'user_title'


class Zone(models.Model):
    name = models.CharField(max_length=200)
    abb = models.CharField(max_length=20)
    original_description = models.TextField()
    status = models.BooleanField(default=True)
    for_facility = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'zone'
        unique_together = ('name', 'abb')


class User(AbstractUser):
    gender_choices = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )
    first_name = models.CharField(max_length=100, null=True, blank=False)
    last_name = models.CharField(max_length=100, null=True, blank=False)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(
        verbose_name='email address',
        max_length=255,
        blank=True,
        null=True,
    )
    profile = models.ImageField(upload_to="profile_picture", blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    gender = models.CharField(max_length=10, choices=gender_choices, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    office = models.ForeignKey('configuration.CollectionCenter', on_delete=models.RESTRICT, null=True)
    title = models.ForeignKey(UserTitle, on_delete=models.RESTRICT, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    REQUIRED_FIELDS = ['email']
    objects = CustomUserManager()

    def __str__(self):
        return f"{self.username}"

    class Meta:
        db_table = 'users'
