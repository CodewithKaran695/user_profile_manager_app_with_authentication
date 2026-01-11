from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')
    bio = models.TextField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=100, blank=True)
    image = models.ImageField(
        upload_to='profile_images/',
        default='profile_images/default.png',
        blank=True
    )


    def __str__(self):
        return self.user.username 