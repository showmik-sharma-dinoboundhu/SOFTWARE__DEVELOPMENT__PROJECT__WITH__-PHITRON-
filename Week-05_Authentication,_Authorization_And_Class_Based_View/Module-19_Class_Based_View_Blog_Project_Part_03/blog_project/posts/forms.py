from django import forms
from . models import posts, commentsSection

class postsForm(forms.ModelForm):
    class Meta:
        model = posts
        # fields = '__all__'
        exclude = ['author']



# Comments Sections Forms:
class commentsForm(forms.ModelForm):
    class Meta:
        model = commentsSection
        fields = ["name", "email", "body"]
        