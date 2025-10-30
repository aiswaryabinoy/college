from django.urls import path
from .import views

urlpatterns = [
    path('',views.loginpage, name='loginpage'),
    path('signuppage',views.signuppage, name='signuppage'),
    path('add_details',views.add_details, name='add_details'),
    path('adminhome',views.adminhome, name='adminhome'),
    path('userhome',views.userhome, name='userhome'),
    path('login_fun',views.login_fun, name='login_fun'),
    path('logoutfun',views.logoutfun, name='logoutfun')
    
]