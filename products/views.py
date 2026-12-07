from django.shortcuts import render
from django.http.response import Http404
from .models import Product
from django.urls import reverse
# Create your views here.

temp_data = [

    {"id": 1, "name": "pen", "price": 23.45, "stock": 34},
    {"id": 2, "name": "pencil", "price": 45, "stock": 4},
    {"id": 3, "name": "bottle", "price": 59, "stock": 3},
    {"id": 4, "name": "cards", "price": 87, "stock": 5},
    {"id": 5, "name": "paper", "price": 12, "stock": 54},
    {"id": 6, "name": "foil", "price": 20, "stock": 69},
    {"id": 7, "name": "tape", "price": 56, "stock": 28},
    {"id": 8, "name": "erasers", "price": 23, "stock": 3},
    {"id": 9, "name": "ruler", "price": 45, "stock": 8}
        
]



def product_list(request):
    # data = Product.objects.all()

    url = reverse("product_details", kwargs={"pk":7})
    print(url)
    
    return render(
        request,
        "products/product_list.html",
        {"products": temp_data},
    )


def product_details(request, pk ):
    data ={}


    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
        return Http404(f"product with {pk} does not exist.")


    return render(
       request,
       "products/product_details.html",
       {"data": data}
    )