from django.db import models

class Tourism(models.Model):
    place_name=models.CharField(max_length=200)
    district=models.CharField(max_length=200)
    state=models.CharField(max_length=200)
    nation=models.CharField(max_length=200)
    weather=models.CharField(max_length=200)
    image=models.ImageField(upload_to='photos/')
    description=models.CharField(max_length=8000)

