from django.shortcuts import render

# Create your views here.
def page1(request):
    return render(request,'page1.html')
def page2(request):
    return render(request,'page2.html')
def sum(request):
    return render(request,'sum.html')

def resultsum(request):
    result = None
    if request.method == 'POST':
        try:
            num1 = float(request.POST['num1'])
            num2 = float(request.POST['num2'])
            operation = request.POST['operation']

            if operation == 'add':
                result = num1 + num2
            elif operation == 'sub':
                result = num1 - num2
            elif operation == 'mul':
                result = num1 * num2
            elif operation == 'div':
                result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

        except ValueError:
            result = "Invalid input! Please enter numbers only."

    return render(request, 'sum.html', {'result': result})

def page3(request):
    return render(request,'page3.html')
def navbar(request):
    return render(request,'navbar.html')
def navext(request):
    return render(request,'navext.html')