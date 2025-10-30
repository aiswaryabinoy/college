
from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import User,auth
from django.contrib.auth.decorators import login_required
# Create your views here.
def loginpage(request):
    return render(request,'loginpage.html')


@login_required(login_url="loginpage")
def adminhome(request):
    return render(request,'adminhome.html')


def course(request):
    return render(request,'course.html')

def add_course(request):
    if request.method=='POST':
        cname=request.POST['course']
        fe=request.POST['fee']
        sp=Course(coursename=cname,fees=fe)
        sp.save()
        return redirect('course')
    
def student(request):
    crs=Course.objects.all()
    return render(request,'student.html',{'course':crs})

def add_student(request):
    if request.method=='POST':
        nam=request.POST['name']
        add=request.POST['address']
        ag=request.POST['age']
        dt=request.POST['date']
        dp=request.POST['c']
        cc=Course.objects.get(id=dp)
        std=Student(studentname=nam,address=add,age=ag,joiningdate=dt,course=cc)
        std.save()
        return redirect('show_std')

def show_std(request):
    std=Student.objects.all()
    return render(request,'show_std.html',{'student':std})


def delete(request, id1):
    std = Student.objects.get(id=id1)
    std.delete()
    messages.success(request, "Student deleted successfully.")
    return redirect('show_std')

from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course

def edit_student(request, id):
    student = Student.objects.get(id=id)
    courses = Course.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        age = request.POST.get('age')
        date = request.POST.get('date')
        course_id = request.POST.get('c')

        # Update student fields
        student.studentname = name
        student.address = address
        student.age = age
        student.joiningdate = date
        student.course_id = course_id

        student.save()
        return redirect('show_std')  # Adjust to your list view name

    return render(request, 'edit_student.html', {'student': student, 'course': courses})



def signuppage(request):
    crs=Course.objects.all()
    return render(request,'signuppage.html',{'course':crs})


def user_sign(request): 
    if request.method == 'POST':
        first_name = request.POST['fname']
        last_name = request.POST['lname']
        username = request.POST['uname']
        addr = request.POST['add']
        ag = request.POST['age']
        email = request.POST['mail']
        ph = request.POST['phone']
        password = request.POST['pass']
        cpassword = request.POST['cpass']
        im = request.FILES.get('img')
        cou = request.POST['c']

        if password == cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'This username already exists')
                return redirect('signuppage')
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'This email already exists')
                return redirect('signuppage')
            else:
                user = User.objects.create_user(
                    first_name=first_name,
                    last_name=last_name,
                    username=username,
                    password=password,
                    email=email
                )
                user.save() 
                use = Course.objects.get(id=cou)
                u = User.objects.get(id=user.id)
                reg = Teacher(address=addr, age=ag, phone=ph, image=im,user=u, course=use)
                reg.save()

                # ✅ Add success message
                messages.success(request, 'Registration completed successfully!')
                return redirect('loginpage')  # Redirect to login page after signup
        else:
            messages.info(request, 'Passwords do not match')
            return redirect('signuppage')
    else:
        return render(request, 'loginpage.html')

    
def log(request):
    if request.method == 'POST':
        username = request.POST['usname']
        password = request.POST['passd']
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            if user.is_authenticated:  # Check if the user is authenticated
                if user.is_staff:
                    login(request, user)
                    request.session['user'] = user.username  # Set user session variable
                    return redirect('adminhome')
                else:
                    login(request, user)
                    request.session['user'] = user.username  # Set user session variable
                    messages.info(request, f'Welcome {user}')
                    return redirect('userhome')  # Redirect to techhome after login
            
        else:
            messages.info(request, 'Invalid Username or Password')
            return redirect('loginpage')
    return render(request,'loginpage.html')

def userhome(request):
    if 'user' in request.session:
        return render(request,'userhome.html')
    
def profile(request):
    thr=Teacher.objects.get(user=request.user)
    return render(request,'profile.html',{'teacher':thr})



def edit_teacher(request, id):
    """Render the edit form with existing teacher details."""
    teacher = get_object_or_404(Teacher, id=id)
    courses = Course.objects.all()
    return render(request, 'edit_teacher.html', {'teacher': teacher, 'course': courses})


def update_teacher(request, id):
    """Process the update request and save teacher details."""
    teacher = get_object_or_404(Teacher, id=id)
    user = teacher.user  # Linked Django user

    if request.method == 'POST':
        # Fetch form data
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        username = request.POST.get('uname')
        address = request.POST.get('add')
        age = request.POST.get('age')
        email = request.POST.get('mail')
        phone = request.POST.get('phone')
        course_id = request.POST.get('c')
        image = request.FILES.get('img')

        # Basic validation
        if not (first_name and last_name and username and email and address and age and phone and course_id):
            messages.warning(request, "All fields are required.")
            return redirect('edit_teacher', id=id)

        # Update User model
        user.first_name = first_name
        user.last_name = last_name
        user.username = username
        user.email = email
        user.save()

        # Update Teacher model
        teacher.address = address
        teacher.age = age
        teacher.phone = phone
        teacher.course = get_object_or_404(Course, id=course_id)

        # Handle new image upload (if any)
        if image:
            teacher.image = image

        teacher.save()

        messages.success(request, "Teacher details updated successfully.")
        return redirect('profile')  # redirect to teacher profile or userhome

    # If not POST, redirect safely
    return redirect('edit_teacher', id=id)


def logoutfun(request):
    auth.logout(request)
    return redirect('loginpage')

def show_teachers(request):
    teachers = Teacher.objects.all()
    return render(request, 'show_teachers.html', {'teachers': teachers})

def delete_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    teacher.user.delete()
    messages.success(request, "Teacher deleted successfully.")
    return redirect('show_teachers')
