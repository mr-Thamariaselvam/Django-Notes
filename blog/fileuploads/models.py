from django.db import models

# Create your models here.
class UserData(models.Model):
    username=models.CharField(max_length=255)
    file=models.ImageField(upload_to='userdata')
    uploaded_At=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return super().username