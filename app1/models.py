from datetime import datetime

from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class Role(models.Model):
    role_name = models.CharField(max_length=200)

    def __str__(self):
        return self.role_name

class User(AbstractUser):
    username = models.CharField(max_length=200, unique=False, blank=True, null=True)
    email = models.EmailField(max_length=200, unique=True)

    # one role -> Many Users
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='users', blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

class Ticket(models.Model):
    issue = models.TextField()
    category = models.CharField(max_length=200)
    created_at = models.DateTimeField(default=datetime.now)
    is_priority = models.BooleanField(default=False)
    comment = models.TextField(blank=True, null=True)
    ticket_status = models.CharField(max_length=50, default='NEW')

    # One User -> Many Tickets
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tickets')

    def __str__(self):
        return self.issue