from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class NoteType(models.Model):
    title = models.CharField(max_length=200)

class Note(models.Model):
    title = models.CharField(max_length=200,null=True)
    description = models.TextField()
    note_type = models.ForeignKey(NoteType,on_delete=models.SET_NULL,null=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True)

class UserOtp(models.Model):
    otp = models.IntegerField()
    user = models.ForeignKey(User,on_delete=models.CASCADE)