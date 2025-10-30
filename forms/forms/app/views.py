from django.shortcuts import render, redirect
from .forms import Employeeforms
from .models import Employee

# Create your views here.
def add(request):
    frm=Employeeforms()
    return render(request,'add.html',{'emp_forms':frm})

def add_emp(request):
    if request.method=='POST':
        form=Employeeforms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show')
        
def show(request):        
    emp=Employee.objects.all()
    return render(request,'show.html',{'employee':emp})

def edit(request, id):
    emp1 = Employee.objects.get(id=id)
    form = Employeeforms(instance=emp1)
    if request.method == 'POST':
        form = Employeeforms(request.POST, instance=emp1)
        if form.is_valid():
            form.save()
            return redirect('show')
    else:  
        return render(request, 'edit.html',{'forms':form})

def delete(request, id):
    emp = Employee.objects.get(id=id)
    emp.delete()
    return redirect('show')
