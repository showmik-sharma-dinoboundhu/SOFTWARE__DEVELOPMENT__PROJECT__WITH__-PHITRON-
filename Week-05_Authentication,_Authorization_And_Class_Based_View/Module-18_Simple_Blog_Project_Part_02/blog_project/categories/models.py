from django.db import models

# Create your models here.
class categories(models.Model):
    name = models.CharField(max_length=100)
    
    
    # Slug page:
    slug = models.SlugField(max_length=100, unique=True, null=True, blank=True)
    
    
    # name show:
    def __str__(self):
        return self.name