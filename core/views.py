from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed
from django.shortcuts import render
products = {
        "MacBook Pro": {
            "price": 1999.99,
            "description": "Powerful laptop with the Apple M3 Pro chip."
        },
        "iPhone 16 Pro": {
            "price": 1199.99,
            "description": "Premium smartphone with an advanced camera system."
        },
        "iPad Air": {
            "price": 699.99,
            "description": "Lightweight tablet for work, study, and entertainment."
        },
        "Apple Watch Series 10": {
            "price": 449.99,
            "description": "Smartwatch with fitness and health tracking features."
        },
        "AirPods Pro 2": {
            "price": 249.99,
            "description": "Wireless earbuds with Active Noise Cancellation."
        }
    }

def home(request):
    context = {
        "products": products
    }
    return render(request, 'index.html', context)

def about(request):
    return HttpResponse("This is my about page!")

def product(request, name):
    product = products.get(name)
    if not product:
        return HttpResponseNotFound("Not found!")

    context = {
        "product": product
    }
    return render(request,"product.html", context)

def user(request, userId):
    return HttpResponse(f"User with id {userId}")


def createProduct(request):
    return render(request, "createProduct.html")

def saveProduct(request):
    if request.method != "POST":
        return HttpResponseNotAllowed("Not POST method  ")
    return HttpResponse(f"This is a {request.method} method")
