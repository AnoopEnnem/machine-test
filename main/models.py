from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
import random

class Feedback(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    rating= models.IntegerField()
    comment= models.TextField()

    def __str__(self):
        return self.user.username