from django.contrib import admin
from .import models

# Register your models here.
admin.site.register(models.posts)

# comments section to register
admin.site.register(models.commentsSection)