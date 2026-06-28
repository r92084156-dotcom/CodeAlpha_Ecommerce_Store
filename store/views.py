from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, CartItem


# 1. Sabhi products ko screen par dikhane ke liye view
def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

# 2. Kisi ek product ki full detail kholne ke liye view
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})
# 3. Product ko cart mein add karne ke liye view
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Agar user logged in hai toh uski ID use hogi, nahi toh anonymous/None handle karne ke liye
    user = request.user if request.user.is_authenticated else None
    
    # Agar aapke model mein user required hai, toh hum request ke logged-in user ko pass karenge
    cart_item, created = CartItem.objects.get_or_create(
        product=product,
        user=request.user, # Yeh line user_id ki kami ko poora karegi
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')
# 4. Cart ka saaman dekhne ke liye view
def cart_detail(request):
    cart_items = CartItem.objects.all()
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, 'store/cart_detail.html', {'cart_items': cart_items, 'total_price': total_price})
# 5. User Registration View
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('product_list')
    else:
        form = UserCreationForm()
    return render(request, 'store/register.html', {'form': form})

# 6. User Login View
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('product_list')
    else:
        form = AuthenticationForm()
    return render(request, 'store/login.html', {'form': form})

# 7. User Logout View
def logout_view(request):
    logout(request)
    return redirect('product_list')