from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    #abstract user is a django library for user contains full_name,last_name,email,username
    #password automatically
    bio = models.CharField(max_length=200,default=False)

    def __str__(self):
        return self.username
