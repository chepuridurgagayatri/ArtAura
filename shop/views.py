from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Booking
from .color_logic import suggest_wall_color
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        
        if user is not None:
            login(request, user)
            # This sends them to the home page after success
            return redirect('home') 
        else:
            return render(request, 'shop/login.html', {'error': 'Invalid credentials'})
            
    return render(request, 'shop/login.html')

def home(request):
    query = request.GET.get('q')
    if query:
        products = Product.objects.filter(title__icontains=query)
    else:
        products = Product.objects.all()
    
    suggestion = None
    furniture = request.GET.get('furniture')
    if furniture:
        suggestion = suggest_wall_color(furniture)
        
    return render(request, 'shop/home.html', {
        'products': products,
        'suggestion': suggestion,
        'query': query
    })

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[product_id] = cart.get(product_id, 0) + 1
    request.session['cart'] = cart
    return redirect('home')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    str_id = str(product_id)
    if str_id in cart:
        del cart[str_id]
    request.session['cart'] = cart
    return redirect('view_cart')

def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for p_id, qty in cart.items():
        product = get_object_or_404(Product, id=p_id)
        subtotal = product.price * qty
        items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
        total += subtotal
    return render(request, 'shop/cart.html', {'items': items, 'total': total})

def book_session(request):
    if request.method == 'POST':
        Booking.objects.create(
            student_name=request.POST.get('name'),
            email=request.POST.get('email'),
            session_date=request.POST.get('date'),
            topic=request.POST.get('topic')
        )
        return render(request, 'shop/booking_success.html', {'name': request.POST.get('name')})
    return render(request, 'shop/book_session.html')

def register(request):
    return render(request, 'shop/register.html')