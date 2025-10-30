from django.shortcuts import render, redirect
from .models import Registration
from django.contrib.auth.models import User, auth
from django.contrib import messages
from django.contrib.auth import login


# Create your views here.
def loginpage(request):
    return render(request, 'loginpage.html')

def signuppage(request):
    return render(request, 'signuppage.html')

def add_details(request): 
    if request.method=='POST':
        fname=request.POST['fname']
        lname=request.POST['lname']
        uname=request.POST['uname']
        ag=request.POST['age']
        pwd=request.POST['pass']
        cpwd=request.POST['cpass']
        ph=request.POST['phone']
        mail=request.POST['email']
        if pwd==cpwd:
            if User.objects.filter(username=uname).exists():
                messages.info(request,'Username already exists')
                return redirect('signuppage')
            else:
                usr=User.objects.create_user(first_name=fname,last_name=lname,username=uname,password=pwd,email=mail)
                usr.save()
                u=User.objects.get(id=usr.id)
                reg=Registration(age=ag,phone=ph,user=u)
                reg.save()
                return redirect('/')
        else:
            messages.info(request,' Password doesnot match') 
            return redirect('signuppage')
        
def adminhome(request):
    return render(request, 'adminhome.html')

def userhome(request):
    return render(request, 'userhome.html')        

def login_fun(request):
    if request.method=='POST':
        username=request.POST['usname']
        password=request.POST['passd']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            if user.is_staff:
                login(request,user)
                return redirect('adminhome')
            else:
                login(request,user)
                auth.login(request,user)
                return redirect('userhome')
        else:
            messages.info(request,'Invalid Username or Password')
            return redirect('loginpage')
    return render(request,'signuppage.html')

def logoutfun(request):
    auth.logout(request)
    return redirect('signuppage')


