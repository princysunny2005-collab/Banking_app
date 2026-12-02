from django.urls import path
from accounts import views

urlpatterns = [
    path("",views.home,name="home"),
    path("accounts/",views.accounts,name="accounts"),
    path("about/",views.about,name="about"),
    path("personal/",views.personal,name="personal"),
    path("bussiness/",views.bussiness,name="bussiness"),
    path("contact/",views.contact,name="contact"),
    path("login/",views.login,name="login"),
    path("register/",views.register,name="register")
]