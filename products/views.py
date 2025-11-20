from django.http import HttpResponse
from django.shortcuts import render
from products.models import *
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

