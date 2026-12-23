from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('add/', views.add_posts, name='add_posts'),
    path('add/', views.addPostCreateView.as_view(), name='add_posts'),
    
    # path('edit/<int:id>', views.edit_posts, name='edit_posts'),
    path('edit/<int:id>', views.editPostsView.as_view(), name='edit_posts'),
    
    
    # path('delete/<int:id>/', views.delete_post, name='delete_post'),
    path('delete/<int:id>/', views.deletePostsView.as_view(), name='delete_post'),
    
    # Post details view:
    path("details/<int:pk>/", views.postsDetailsview.as_view(), name="posts_details"),
]