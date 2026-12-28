from django.shortcuts import render

# Time period for Cookies:
from datetime import datetime, timedelta

# Implement Session Expired Feature:
from django.http import HttpResponse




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


# Working With Session Framework:
def setSession(request):
    data = {
        "name" : "Showmik",
        "age" : 24,
        "language" : "Bangle",
    }
    # Session Delete Time Duration:
    print(request.session.get_session_cookie_age())
    print(request.session.get_expiry_date())
    
    request.session.update(data)
    return render(request,"home.html")



# SQLite DB Fun Browser or Data show:
def getSession(request):
# all data togather:
    # data = request.session
    # print(data)
    # return render(request,"get_session.html", {"data" : data})
    
    
# get all data one by one:
    # name = request.session.get("name", "Guest")
    # age = request.session.get("age")
    
    # return render(request,"get_session.html", {"name" : name, "age" : age})



# Implement Session Expired Feature:
    if "name" in request.session:
        name = request.session.get("name", "Guest")
        age = request.session.get("age")
        request.session.modified = True
        return render(request,"get_session.html", {"name" : name, "age" : age})
    
    else:
        return HttpResponse("Your Session Has Been Expired. Login Again.")



# Delete session:
def deleteSession(request):
    # for Particular data from DB:
    # del request.session["name"]
    # return render(request, "del_session.html")

    # Delete the whole data from DB:
    request.session.flush()
    return render(request, "del_session.html")
