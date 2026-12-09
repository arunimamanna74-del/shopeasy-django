from django.shortcuts import render, redirect
from django.http.request import HttpRequest
from django.http.response import JsonResponse
from django.views.decorators.http import require_GET, require_POST, require_http_methods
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


@require_http_methods(["GET", "POST"])
def product_list(request: HttpRequest):
    if request.POST:
        
        return
    
    data = temp_data[:]
    max_price = request.GET.get("max_price")

    if max_price:
        for pr in temp_data:
            if pr["price"] >= int(max_price):
                data.remove(pr)

    
    return render(
        request,
        "products/product_list.html",
        {"products": data},
    )


def product_details(request, pk ):
    data ={}


    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
       return redirect("products:list")

    return render(
       request,
       "products/product_details.html",
       {"data": data}
    )


def product_json(request, pk:int):
    data = {}

    for i in temp_data:
        if i["id"] == pk:
            data = i
            break


    if not data:
        return JsonResponse(
            {
            "error":  f"product with ID: '{pk} does not exist.",
            "status_code": 404,
            }
        )    

    return JsonResponse({
        "id": data["id"],
        "name": data["name"],
        "price": data["price"],
        "stock": data["stock"],

    })
