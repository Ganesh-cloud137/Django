from django.db import models

class UserProfile(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50 ,default='1234')
    gender = models.CharField(max_length=10)
    skills = models.CharField(max_length=100)
    about = models.TextField(max_length=200)
    profile_pic = models.ImageField(upload_to='profile_pics/')

    def __str__(self):
        return self.username

