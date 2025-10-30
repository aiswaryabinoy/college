from django.shortcuts import render
from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import auth
from django.db.models import Q
import random

# Create your views here.
def homepage(request):
    return render(request,'homepage.html')

def teacher_signup(request):
    return render(request,'teacher_signup.html')

def student_signup(request):
    return render(request,'student_signup.html')

def student_register_fun(request):
    if request.method=='POST':
        fname=request.POST['fname']
        lname=request.POST['lname']
        uname=request.POST['uname']
        age=request.POST['age']
        phone=request.POST['phone']
        mail=request.POST['email']
        us=request.POST['stud']
        if CustomUser.objects.filter(username=uname) or CustomUser.objects.filter(email=mail).exists():
            messages.error(request,'Username or email already exists')
            return render(request,'student_signup.html')
        else:
            user=CustomUser.objects.create_user(first_name=fname,last_name=lname,username=uname,email=mail,user_type=us)
            user.save()
            tea=Student(Age=age,Phone_number=phone,user=user)
            tea.save()
            subject='Regsitration confirmation'
            message='Registration is success ,please wait for admin approval...'
            send_mail(subject,"Hello "+uname+' '+message,settings.EMAIL_HOST_USER,{mail})
            messages.success(request,'User registration success.Please wait for admin approval..')
            return redirect('student_signup')
        
def teacher_register_fun(request):
    if request.method=='POST':
        fname=request.POST['fname']
        lname=request.POST['lname']
        uname=request.POST['uname']
        age=request.POST['age']
        phone=request.POST['phone']
        mail=request.POST['email']
        us=request.POST['teach']
        if CustomUser.objects.filter(username=uname) or CustomUser.objects.filter(email=mail).exists():
            messages.error(request,'Username or email already exists')
            return render(request,'teacher_signup.html')
        else:
            user=CustomUser.objects.create_user(first_name=fname,last_name=lname,username=uname,email=mail,user_type=us)
            user.save()
            tea=Teacher(Age=age,Phone_number=phone,user=user)
            tea.save()
            subject='Regsitration confirmation'
            message='Registration is success ,please wait for admin approval...'
            send_mail(subject,"Hello "+uname+' '+message,settings.EMAIL_HOST_USER,{mail})
            messages.success(request,'User registration success.Please wait for admin approval..')
            return redirect('teacher_signup')
        
   

def teacherhome(request):
    return render(request,'teacherhome.html')  

def studenthome(request):
    return render(request,'studenthome.html')  

def loginpage(request):
    return render(request,'loginpage.html')  

def login_fun(request):
    if request.method=='POST':
        usname=request.POST['uname']
        passw=request.POST['pass']
        user=authenticate(username=usname,password=passw)
        if user is not None:
            if user.user_type == 1:
                login(request,user)
                return redirect('adminhome')
            elif user.user_type == 2:
                auth.login(request,user)
                return redirect('teacherhome')
            elif user.user_type == 3:
                auth.login(request,user)
                return redirect('studenthome')
        else:
            messages.info(request,"Invalid username or password...")
            return redirect('loginpage')
        
def adminhome(request):
    pen=CustomUser.objects.filter(status='0').count()
    pend=pen-1
    return render(request,'adminhome.html',{'pending':pend})           
        
def aprovalpage(request):
    e=CustomUser.objects.filter(~Q(user_type=1))
    return render(request,'aprovalpage.html',{'user':e})        

def aprove(request,k):
    usr=CustomUser.objects.get(id=k)
    if usr.user_type == 2:
        usr.status='1'
        usr.save()
        user1=CustomUser.objects.get(id=k)
        tea=Teacher.objects.get(user=k)
        pas=str(random.randint(100000,999999))
        user1.set_password(pas)
        user1.save()
        tu=tea.user.username
        te=tea.user.email
        subject='Admin approved'
        message='username:'+str(tu)+"\n"+'password:'+str(pas)+"\n"+'email:'+str(te)
        send_mail(subject,message,settings.EMAIL_HOST_USER,{usr.email})
        messages.info(request,'User approved')
        return redirect('aprovalpage')
    if usr.user_type == 3:
        usr.status='1'
        usr.save()
        passw=CustomUser.objects.get(id=k)
        stu=Student.objects.get(user=k)
        spas=str(random.randint(100000,999999))
        passw.set_password(spas)
        passw.save()
        su=stu.user.username
        se=stu.user.email
        subject='Admin approved'
        message='username:'+str(su)+"\n"+'password:'+str(spas)+"\n"+'email:'+str(se)
        send_mail(subject,message,settings.EMAIL_HOST_USER,{usr.email})
        messages.info(request,'User approved')
        return redirect('aprovalpage')
    
def disaprove(request,k):
    usr=CustomUser.objects.get(id=k)
    if usr.user_type == 2:
        usr.status='2'
        usr.save()
        messages.info(request,'User Disapproved')
        return redirect('aprovalpage')
    if usr.user_type == 3:
        usr.status='2'
        usr.save()
        messages.info(request,'User Disapproved')
        return redirect('aprovalpage')  

def resetpass(request):
    return render(request,'resetpass.html')     

def reset_password_fun(request):
    if request.method == 'POST':
        current_password = request.POST['currentpass']
        pas = request.POST['newpass']
        cpas = request.POST['confirmpass']

        if not request.user.check_password(current_password):
            messages.error(request, 'Current password is incorrect.')
            return redirect('resetpass')
        
        if pas == cpas:
            if len(pas) < 8 or not any(char.isupper() for char in pas) \
                or not any(char.isdigit() for char in pas) \
                or not any(char in '!@#$%^&*()_+-=[]{}|;:,.<>?/~' for char in pas):
                messages.error(request, 'Password must be at least 8 characters long and contain at least one uppercase letter, one digit, and one special character.')
                return redirect('resetpass')
            else:
                usr = request.user.id
                tsr = CustomUser.objects.get(id=usr)
                tsr.set_password(pas)  
                tsr.save()
                messages.success(request, 'Password reset successfully.')
                return redirect('loginpage')
        else:
            messages.error(request, 'Passwords do not match.')
            return redirect('resetpass')
    
    return render(request, 'resetpass.html')



