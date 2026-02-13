from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Product, Service, Booking, Vehicle, ForumPost
from .forms import VehicleForm, BookingForm, ForumForm

# ------------------ HOME ------------------
def home(request):
    return render(request, 'home.html')

# ------------------ REGISTER ------------------
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

# ------------------ DASHBOARD ------------------
@login_required
def dashboard(request):
    vehicles = Vehicle.objects.filter(user=request.user)
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {
        'vehicles': vehicles,
        'bookings': bookings
    })

# ------------------ ADD VEHICLE ------------------
@login_required
def add_vehicle(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST, request.FILES)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.user = request.user
            vehicle.save()
            return redirect('dashboard')
    else:
        form = VehicleForm()
    return render(request, 'add_vehicle.html', {'form': form})

# ------------------ PRODUCTS ------------------
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

# ------------------ SERVICES ------------------
def service_list(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})

# ------------------ BOOK SERVICE ------------------
@login_required
def book_service(request, id):
    service = get_object_or_404(Service, id=id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.service = service
            booking.status = "Confirmed"  # force confirmed
            booking.save()
            return redirect('dashboard')
    else:
        form = BookingForm()
    
    return render(request, 'core/book_service.html', {'service': service, 'form': form})

# ------------------ FORUM ------------------
def forum(request):
    posts = ForumPost.objects.all()
    return render(request, 'forum.html', {'posts': posts})

@login_required
def add_post(request):
    if request.method == "POST":
        form = ForumForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('forum')
    else:
        form = ForumForm()
    return render(request, 'add_post.html', {'form': form})
