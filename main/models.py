from django.db import models

class Departments(models.Model):
    dep_name = models.CharField (max_length= 100)
    location = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField()
    price = models.IntegerField(default=0)
   
    
    def __str__(self):
        return self.dep_name