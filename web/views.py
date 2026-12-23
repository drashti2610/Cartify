from django.shortcuts import render,redirect
from django.http import HttpRequest,request
from django.contrib import messages
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, ProductForm
from django.shortcuts import get_object_or_404
from .models import Product
from .models import Cart, CartItem 
from django.db.models import Sum, F


def base(request):
    return render(request,'web/base.html')

def register(request):
    next_url = request.POST.get('next') or request.GET.get('next') or '/'
    """Handles user registration."""
    if request.method == 'POST':
        e_commerce = CustomUserCreationForm(request.POST)
        if e_commerce.is_valid():
            user = e_commerce.save()
            auth_login(request, user)
            messages.success(request, 'Registration successful! You are now logged in.')
            return redirect('product_list')
        else:
            messages.error(request, 'Registration failed. Please correct the errors below.')
    else:
        e_commerce = CustomUserCreationForm()

    return render(request, 'web/register.html', {'e_commerce': e_commerce, 'next': next_url})

# @login_required
def custom_login_view(request):
    next_url = request.POST.get('next') or request.GET.get('next') or '/'
    """Handles user login."""
    if request.method == 'POST':
        e_commerce = AuthenticationForm(data=request.POST)
        if e_commerce.is_valid():
            user = e_commerce.get_user()
            auth_login(request, user)
            next_url = request.POST.get('next', '/') 
            return redirect(next_url)
    else:
        e_commerce = AuthenticationForm()

    return render(request, 'web/login.html', {'e_commerce': e_commerce, 'next': next_url})

def shop(request):
    return render(request,'web/shop.html')

def new_arrivals(request):
    products = Product.objects.all()
    return render(request, 'web/new_arrivals.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'web/product_details.html', {'product': product})

def cart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_items = cart.cartitem_set.select_related('product').all()
        
        subtotal = cart_items.aggregate(
            subtotal=Sum(F('product__price') * F('quantity'))
        )['subtotal'] or 0
        shipping = 0 if subtotal > 600 else 10 
        total = subtotal + shipping
        
        context = {
            'cart_items': cart_items,
            'subtotal': subtotal,
            'shipping': shipping,
            'total': total
        }
    else:
        messages.info(request, "Please login to view your cart")
        return redirect('login')
    
    return render(request, 'web/cart.html', context)

def add_to_cart(request, product_id):
    if not request.user.is_authenticated:
        messages.info(request, "Please login to add items to cart")
        return redirect('login')
    
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f"Added {product.name} to your cart")
    return redirect('cart')

def remove_from_cart(request, item_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    product_name = cart_item.product.name
    cart_item.delete()
    
    messages.success(request, f"Removed {product_name} from your cart")
    return redirect('cart')
