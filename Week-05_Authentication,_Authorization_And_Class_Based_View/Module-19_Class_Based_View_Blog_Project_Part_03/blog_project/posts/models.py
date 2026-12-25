from django.db import models
from categories.models import categories
# from author.models import author
from django.contrib.auth.models import User


# Create your models here.
class posts(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    
    catagories = models.ManyToManyField(categories)  # ekta post multiple categories er modde thakte pare abr ekta catagories te multiple post thakte pare
    
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # title show
    def __str__(self):
        return self.title
    
     
    # Media Files In DJango:
    # Global Media folder:
        # image = models.ImageField(upload_to='uploads/', blank=True, null=True)
    
    # Apps Media Folders:
    image = models.ImageField(upload_to='posts/Media/uploads/', blank=True, null=True)
    

# Comments Section In Blog Projecct:
class commentsSection(models.Model):
    post = models.ForeignKey(posts, on_delete=models.CASCADE, related_name="comments")
    name = models.CharField(max_length=30)
    # email = models.EmailField(unique=True)
    email = models.EmailField()
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)    # Jkhn ei clas er obj toiri hobe sei time ta rekhe dibe.
    
    
    # Comments karir name show korar jonno:
    def __str__(self):
        return f"Comments by {self.name}"