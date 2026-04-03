from django.db import models

# Create your models here.
class school(models.Model):
    sch_rid=models.IntegerField(unique=True)
    sch_name=models.CharField(max_length=20)

    
