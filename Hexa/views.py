from django.shortcuts import render

# Create your views here.

def index(request):

    return render(request, 'Hexa/index.html')

def about(request):
    return render(request, 'Hexa/about.html')

def contact(request):
    return render(request, 'Hexa/contact.html')

def products(request):
    return render(request, 'Hexa/products.html')

def single_product(request):
    return render(request, 'Hexa/single_product.html')