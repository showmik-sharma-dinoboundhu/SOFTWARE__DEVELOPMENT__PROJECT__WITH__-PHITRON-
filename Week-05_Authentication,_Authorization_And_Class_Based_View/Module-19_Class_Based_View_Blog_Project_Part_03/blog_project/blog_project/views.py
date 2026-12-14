from django.shortcuts import render
from posts.models import posts
from categories.models import categories

# def home(request):
    # return render(request, 'home.html')
    
    
    # Frontend work:
    # data = posts.objects.all()
    # for post in data:
    #     print(post.title)
    #     print(post.categories.all())

    # print(data)
    # return render(request, 'home.html', {'data' : data})
    
    
    # Filtering Categories:
    # data = posts.objects.all()
    # categoriez = categories.objects.all()
    # return render(request, 'home.html', {'data' : data, 'categories' : categoriez})
    
    
    
    
#this for filtering posst categories using slug
def home(request, categories_slug = None): 
    # Filtering Categories:
    data = posts.objects.all()
    
    # posts filter kora:
    if categories_slug is not None:
        Catagories = categories.objects.get(slug = categories_slug)
        data = posts.objects.filter(catagories = Catagories)
        
    categoriez = categories.objects.all()
    return render(request, 'home.html', {'data' : data, 'categories' : categoriez})