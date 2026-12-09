from django.contrib import admin
from .import models

# Register your models here.
# admin.site.register(models.categories)


# slug work:
class categoriesAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug' : ('name',)}  #'name' eta models.py er name element theke neya
    list_display = ['name', 'slug']
    
admin.site.register(models.categories, categoriesAdmin)