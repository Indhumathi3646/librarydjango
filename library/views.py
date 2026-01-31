from django.shortcuts import render,redirect
from .models import Registration,Order
from django.shortcuts import get_object_or_404

# Create your views here.

def home(req):
    return render(req, 'library/index.html')
def index(req):
    return render(req, 'library/index.html')
def about(req):
    return render(req, 'library/about.html')
# def cart(req):
#     return render(req, 'library/cart.html')
from django.shortcuts import render, redirect

from django.shortcuts import render, redirect

def adminlogin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username == "admin" and password == "1234":
            request.session['is_admin'] = True   
            return redirect("dashboard")         

        else:
            return render(request, "library/adminlogin.html", {
                "error": "Invalid username or password"
            })

    return render(request, "library/adminlogin.html")


def register(request):
    if request.method == "POST":
        Registration.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            email=request.POST.get("email"),
            password=request.POST.get("password"),
            location=request.POST.get("location"),
        )
        return redirect("index") 

    return render(request, "library/register.html")
def register_list(request):
    data = Registration.objects.all()
    return render(request, "library/register_list.html", {"data": data})

def checkout(request):
    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        payment = request.POST.get('payment')

        Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            payment_method=payment
        )

        return redirect('sucess')

    return render(request, "library/checkout.html")
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, "library/order_list.html", {'orders': orders})

def sucess(req):
    return render(req, 'library/sucess.html')
def dashboard(request):
    if not request.session.get('is_admin'):
        return redirect('adminlogin')

    return render(request, "library/dashboard.html")
def register_update(request, id):
    user = get_object_or_404(Registration, id=id)

    if request.method == "POST":
        user.name = request.POST.get("name")
        user.age = request.POST.get("age")
        user.email = request.POST.get("email")
        user.location = request.POST.get("location")
        user.save()

        return redirect("register_list")

    return render(request, "library/register.html", {"user": user})
def register_delete(request, id):
    user = get_object_or_404(Registration, id=id)
    user.delete()
    return redirect("register_list")

def cart(request):
    products = [
        {
            "name": "Horlicks",
            "price": 34.00,
            "desc": "Sweet molted milk hot drink",
            "image": "library/img/cartbook.png!w700wp"
        },
        {
            "name": "Boost",
            "price": 29.00,
            "desc": "Energy health drink",
            "image": "library/img/cartbook.png!w700wp"
        },
        {
            "name": "Boost",
            "price": 29.00,
            "desc": "Energy health drink",
            "image": "library/img/cartbook.png!w700wp"
        },
        {
            "name": "Boost",
            "price": 29.00,
            "desc": "Energy health drink",
            "image": "library/img/cartbook.png!w700wp"
        },
        {
            "name": "Boost",
            "price": 29.00,
            "desc": "Energy health drink",
            "image": "library/img/cartbook.png!w700wp"
        },
        {
            "name": "Boost",
            "price": 29.00,
            "desc": "Energy health drink",
            "image": "library/img/cartbook.png!w700wp"
        },
    ]
    return render(request, "library/cart.html", {"products": products})
