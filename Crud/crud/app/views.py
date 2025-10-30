from django.shortcuts import render, redirect
from .models import ProductDetails 
import os

# Create your views here.
def products(request):
    return render(request, 'products.html')
    
def add_details(request):
    if request.method=='POST':
        pdtname=request.POST['pdtname']
        des=request.POST['des']
        quantity=request.POST['quantity']
        price=request.POST['price']
        image=request.FILES.get('img')
        product=ProductDetails(productname=pdtname,description=des,quantity=quantity,price=price,image=image)
        product.save()
        return redirect('show_details')

def show_details(request):
    pdt=ProductDetails.objects.all()
    return render(request, 'show_details.html', {'product':pdt}) 

def delete(request, pk):
    pdt = ProductDetails.objects.get(id=pk)
    pdt.delete()
    return redirect('show_details')

def edit(request, pk):
    pdt = ProductDetails.objects.get(id=pk)
    return render(request,'edit.html', {'product':pdt})

def edit_details(request,pk):
    if request.method=='POST':
        product=ProductDetails.objects.get(id=pk)
        product.productname=request.POST.get('pdtname')
        product.description=request.POST.get('des')
        product.quantity=request.POST.get('quantity')
        product.price=request.POST.get('price')
        new_image=request.FILES.get('img')
        if new_image:
            if product.image:
                os.remove(product.image.path)
                product.image=new_image
        product.save()
        return redirect('show_details')

def card(request,p):
    pdt = ProductDetails.objects.get(id=p)
    return render(request, 'card.html',{'product':pdt})