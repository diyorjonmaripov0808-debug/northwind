from django.http import HttpResponse
from django.shortcuts import render, redirect
from products.models import *
from products.forms import *
# Create your views here.

def salom(request):
     return HttpResponse("salom")

def index(request):
    products = Products.objects.all()
    categories = Categories.objects.all()
    suppliers = Suppliers.objects.all()
    context = {
        'title': 'Title',
        'products':products,
        'categories':categories,
        'suppliers':suppliers
         }
    return render(request,'index.html',context)


def category(request,pk):
    products = Products.objects.filter(category=pk)
    categories = Categories.objects.all()
    context = {
        'title': 'Title',
        'products': products,
        'categories': categories,
    }
    count = Products.objects.all().count()
    return render(request,'category.html',context)


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ProductForm()
    return render(request,'add_product.html',{'form':form})


def add_supplier(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = SupplierForm()
        return render(request,'add_supplier.html',{'form':form})