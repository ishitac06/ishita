from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    message=models.TextField()
    choice=models.CharField(max_length=100)
    slug = models.SlugField(default="", null=False)
    
    def __str__(self):
        return self.name
    