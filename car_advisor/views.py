from urllib import request
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
import datetime
from django.views.generic import ListView
from .models import Vehicle, ContactMessage, Review
from django.contrib import messages


def home(request):
    # Show only the top 3 cars on the home page
    vehicles = Vehicle.objects.all().order_by('-reliability_score')[:3] 
    
    # Fetch distinct brands from the DB for the dropdown
    brands = Vehicle.objects.values_list('brand', flat=True).distinct()

    return render(request, "car_advisor/home.html", {
        "vehicles": vehicles,
        "brands": brands
    })

def cars_list(request):
    vehicles = Vehicle.objects.all()
    
    # Grab what the user searched for
    brand_query = request.GET.get('brand')
    year_query = request.GET.get('year')

    # Filter the database if a search was made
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

def compare(request):
    selected_ids = request.GET.getlist('vehicle_ids')
    compare_list = Vehicle.objects.filter(id__in=selected_ids)
    recommendation = max(compare_list, key=lambda v: v.affordability_score()) if compare_list else None

    return render(request, "car_advisor/compare.html", {
        "compare_list": compare_list,
        "recommendation": recommendation,
        "all_cars": Vehicle.objects.all() # To populate the dropdowns
    })

def services(request):
    return render(request, "car_advisor/services.html")

def contact(request):
    return render(request, "car_advisor/contact.html")

def contact(request):
    if request.method == 'POST':
        # 1. Grab the data from the HTML form
        name = request.POST.get('name')
        email = request.POST.get('email')
        inquiry_type = request.POST.get('inquiry_type')
        message = request.POST.get('message')
        
        # 2. Save it to the database
        ContactMessage.objects.create(
            name=name,
            email=email,
            inquiry_type=inquiry_type,
            message=message
        )
        
        # 3. Create a success message to show the user
        messages.success(request, "Your message was sent successfully! An advisor will review it shortly.")
        
        # 4. Refresh the page to clear the form
        return redirect('contact')
        
    return render(request, 'car_advisor/contact.html')


def add_review(request, vehicle_id):
    if request.method == "POST":
        vehicle = get_object_or_404(Vehicle, id=vehicle_id)
        rating = request.POST.get("rating")
        comment = request.POST.get("comment")
        
        # This creates the review in your database
        Review.objects.create(
            vehicle=vehicle,
            user=request.user if request.user.is_authenticated else None,
            rating=rating,
            comment=comment
        )
    return redirect('cars') # Redirect back to the inventory page

def feedback_report(request):
    reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'car_advisor/feedback_report.html', {'reviews': reviews})

# Add these imports to the TOP of your views.py
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Automatically log them in after sign up
            return redirect('cars') # Send them to the inventory
    else:
        form = UserCreationForm()
    return render(request, 'car_advisor/register.html', {'form': form})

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

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')