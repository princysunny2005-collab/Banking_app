from django.shortcuts import render

def home(requset):
    return render(requset,"home.html")
def accounts(request):
    return render(request,"accounts.html")
def about(request):
    return render(request,"about.html")
def personal(request):
    return render(request,"personal.html")

def bussiness(request):
    return render(request,"bussiness.html")

def login(request):
    return render(request,"login.html")

def contact(request):
    return render(request,"contact.html")

def register(request):

    return render(request,"register.html")