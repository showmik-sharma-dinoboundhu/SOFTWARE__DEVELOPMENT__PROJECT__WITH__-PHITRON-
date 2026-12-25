from django.shortcuts import render, redirect
from . import forms
from . import models
# import login_required:
from django.contrib.auth.decorators import login_required

# class based view to import createView:
from django.views.generic import CreateView
# reverse_lazy() import:
from django.urls import reverse_lazy

# class base view to import UpdateView or EditView:
from django.views.generic import UpdateView

# Class base view to import DeleteView:
from django.views.generic import DeleteView

# fun @login_required exchance of class to use @mehtod_decorator:
from django.utils.decorators import method_decorator

# Class base view to import LoginView:
from django.contrib.auth.views import LoginView

# Class base view to import DetailView:
from django.views.generic import DetailView





# Create your views here.
@login_required
def add_posts(request):
    # return render (request, 'add_posts.html')


    # Backend work ----> Posts er form er data save
    # POST request hole:
    if request.method == "POST":
        posts_form = forms.postsForm(request.POST)
        if posts_form.is_valid():
            
            
            # posts_form.cleaned_data['author'] = request.user
            
            # author show na korano:
            posts_form.instance.author = request.user
            
            
            posts_form.save()
            return redirect('add_posts')
        
    # get request hole:
    else:
        posts_form = forms.postsForm()
        
    return render (request, 'add_posts.html', {'form' : posts_form})
 
 
 
#  Class based view of add_posts:
@method_decorator(login_required, name="dispatch")
class addPostCreateView(CreateView):
    model = models.posts
    form_class = forms.postsForm
    template_name = "add_posts.html"
    success_url = reverse_lazy("add_posts")
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)



 
 
@login_required 
def edit_posts(request, id):
    # edit things:
    post = models.posts.objects.get(pk = id) #pk = pirmary key
    # print(post.title)
    posts_form = forms.postsForm(instance=post)
    
    
    
    # First when post was writen:
    # return render (request, 'add_posts.html')


    # Backend work ----> Posts er form er data save
    # POST request hole:
    if request.method == "POST":
        posts_form = forms.postsForm(request.POST, instance=post)
        if posts_form.is_valid():
            
            # author show na korano:
            posts_form.instance.author = request.user
            
            posts_form.save()
            return redirect('homepage')
        
    # get request hole:
    # else:
    #     posts_form = forms.postsForm()
        
    return render (request, 'add_posts.html', {'form' : posts_form})
 
 



# Using Class based View to Edit_Posts:
@method_decorator(login_required, name="dispatch")
class editPostsView(UpdateView):
    model = models.posts
    form_class = forms.postsForm
    template_name = "add_posts.html"
    pk_url_kwarg = "id"
    success_url = reverse_lazy("profile")





@login_required
def delete_post(request,id):
        post = models.posts.objects.get(pk = id) #pk = pirmary key
        post.delete()
        return redirect('homepage')




# Using Class Based view to Delete_Posts:
@method_decorator(login_required, name="dispatch")
class deletePostsView(DeleteView):
    model = models.posts
    template_name = "delete.html"
    pk_url_kwarg = "id"
    success_url = reverse_lazy("profile")




# Class Based View for Post Details After Entering The Link:
class postsDetailsview(DetailView):
    model = models.posts
    # pk_url_kwarg = 'pk'
    template_name = "posts_details.html"
    
    
    
    # Fun for comments POST method.
    def post(self, request, *args, **kwargs):
        commnet_form = forms.commentsForm(data=self.request.POST)
        post = self.get_object()
        if commnet_form.is_valid():
            new_comment = commnet_form.save(commit=False)
            new_comment.post = post # type: ignore
            new_comment.save() # type: ignore
                
        return self.get(request, *args, **kwargs)
        
        
    
    
    def get_context_data(self,**kwargs):
    # Updated Code:
        context = super().get_context_data(**kwargs)
        post = self.object    #post model er obj eikhane store korlam
        comments = post.comments.all()
        comment_form = forms.commentsForm()
        
        context["comments"] = comments
        context["comment_form"] = comment_form
        return context
    
        
        
        
    # Before Code :
        # context = super().get_context_data(**kwargs)
        # post = self.object    #post model er obj eikhane store korlam
        # comments = post.comments.all()
        # if self.request.method == "POST":
        #     commnet_form = forms.commentsForm(data=self.request.POST)
        #     if commnet_form.is_valid():
        #         new_comment = commnet_form.save(commit=False)
        #         new_comment.post = post # type: ignore
        #         new_comment.save() # type: ignore
                
        #         # get POST work to submit comment in page:
        #         return redirect("post_detail")
        
        # else:
        #     commnet_form = forms.commentsForm()
        
        # context["comments"] = comments
        # context["comment_form"] = commnet_form
        # return context
        