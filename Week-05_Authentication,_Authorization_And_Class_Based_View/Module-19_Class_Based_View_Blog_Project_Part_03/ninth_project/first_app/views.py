from django.shortcuts import render

# Time period for Cookies:
from datetime import datetime, timedelta

# Create your views here.
# Cookies:
def home(request):
    response = render(request, "home.html")
    response.set_cookie("name", "showmik")
    # response.set_cookie("name", "dinoboundhu", max_age=60*3)
    
    # Longest Time Period to access Cookies:
    response.set_cookie("name", "dinoboundhu", expires=datetime.utcnow()+timedelta(days=10))
    return response


# Cookies found in Get Format:
def getCookies(request):
    name = request.COOKIES.get("name")
    print(request.COOKIES)
    return render(request, "get_cookies.html", {"name" : name})


# Delete Cookies:
def deleteCookies(request):
    response = render(request, "delete.html")
    response.delete_cookie("name")
    return response
    