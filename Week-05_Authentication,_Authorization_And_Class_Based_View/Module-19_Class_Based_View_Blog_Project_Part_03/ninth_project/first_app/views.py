from django.shortcuts import render

# Create your views here.
# Cookies:
def home(request):
    response = render(request, "home.html")
    response.set_cookie("name", "showmik")
    response.set_cookie("name", "dinoboundhu")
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
    