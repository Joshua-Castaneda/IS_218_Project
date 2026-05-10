from urllib import request
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
import datetime
from django.views.generic import ListView
from .models import Vehicle, ContactMessage, Review
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout

# Homepage that shows top 3 most reliable cars
def home(request):
    vehicles = Vehicle.objects.all().order_by('-reliability_score')[:3] 
    brands = Vehicle.objects.values_list('brand', flat=True).distinct()

    return render(request, "car_advisor/home.html", {
        "vehicles": vehicles,
        "brands": brands
    })

# Full inventory with search and filter options
def cars_list(request):
    vehicles = Vehicle.objects.all()
    
    # Gets search filters from URL params
    brand_query = request.GET.get('brand')
    year_query = request.GET.get('year')

    # Applies selected filters if user searched
    if brand_query and brand_query != 'All':
        vehicles = vehicles.filter(brand__iexact=brand_query)
    if year_query and year_query != 'All':
        vehicles = vehicles.filter(year_category=int(year_query))

    brands = Vehicle.objects.values_list('brand', flat=True).distinct()

    return render(request, "car_advisor/cars.html", {
        "vehicles": vehicles,
        "brands": brands,
        "selected_brand": brand_query,
        "selected_year": year_query
    })

# Compares multiple vehicles side-by-side
def compare(request):
    selected_ids = request.GET.getlist('vehicle_ids')
    compare_list = Vehicle.objects.filter(id__in=selected_ids)
    # Finds the best deal based on affordability score
    recommendation = max(compare_list, key=lambda v: v.affordability_score()) if compare_list else None

    return render(request, "car_advisor/compare.html", {
        "compare_list": compare_list,
        "recommendation": recommendation,
        "all_cars": Vehicle.objects.all()
    })

# Services info page
def services(request):
    return render(request, "car_advisor/services.html")

# Handles contact form submissions
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        inquiry_type = request.POST.get('inquiry_type')
        message = request.POST.get('message')
        
        # Saves to database
        ContactMessage.objects.create(
            name=name,
            email=email,
            inquiry_type=inquiry_type,
            message=message
        )
        
        messages.success(request, "Your message was sent successfully! An advisor will review it shortly.")
        return redirect('contact')
        
    return render(request, 'car_advisor/contact.html')


# Lets users submit reviews for vehicles
def add_review(request, vehicle_id):
    if request.method == "POST":
        vehicle = get_object_or_404(Vehicle, id=vehicle_id)
        rating = request.POST.get("rating")
        comment = request.POST.get("comment")
        
        # Save review to database
        Review.objects.create(
            vehicle=vehicle,
            user=request.user if request.user.is_authenticated else None,
            rating=rating,
            comment=comment
        )
    return redirect('cars')


# Admin dashboard showing all reviews
def feedback_report(request):
    reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'car_advisor/feedback_report.html', {'reviews': reviews})


# New user registration
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto logging in after registration
            return redirect('cars')
    else:
        form = UserCreationForm()
    return render(request, 'car_advisor/register.html', {'form': form})


# User login
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('cars')
    else:
        form = AuthenticationForm()
    return render(request, 'car_advisor/login.html', {'form': form})


# User logout
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')