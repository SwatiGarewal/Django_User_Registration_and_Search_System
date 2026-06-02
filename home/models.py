from django.db import models
import datetime
import random

# Create your models here.

#----------generate_custom_id
def generate_custom_id():
    from django.utils import timezone

    while True:
        date_part = timezone.now().strftime("%d%m%Y")
        random_part = str(random.randint(1, 9999))
        custom_id = f"{date_part}-{random_part}"

        if not UserData.objects.filter(custom_id=custom_id).exists():
            return custom_id
#--------------UserData
class UserData(models.Model):
    custom_id = models.CharField(max_length=20, default=generate_custom_id, unique=True)
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15, unique=True)    
    date = models.DateField()
    photo = models.ImageField(upload_to='photos/')

    def __str__(self):
        return self.name