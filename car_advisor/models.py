# from django.db import models
# from django.utils import timezone


# class Vehicle(models.Model):
#     COST_CHOICES = [('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')]
#     YEAR_CHOICES = [(5, '5-Year Old'), (10, '10-Year Old')]
#     FUEL_CHOICES = [('Petrol', 'Petrol'), ('Hybrid', 'Hybrid'), ('EV', 'EV')]

#     brand = models.CharField(max_length=50)
#     model_name = models.CharField(max_length=50)
#     year_category = models.IntegerField(choices=YEAR_CHOICES)
#     trim = models.CharField(max_length=50, default="Top-Tier")
#     description = models.CharField(max_length=200)
    
#     # Mockup Specific Fields
#     price = models.IntegerField(default=15000, help_text="Used market price")
#     seats = models.IntegerField(default=5)
#     fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default='Petrol')
#     image = models.ImageField(upload_to='car_images/', blank=True, null=True)

#     # Core Insights
#     maintenance_cost_level = models.CharField(max_length=10, choices=COST_CHOICES)
#     avg_annual_maintenance = models.DecimalField(max_digits=10, decimal_places=2)
#     safety_rating = models.FloatField()
#     reliability_score = models.IntegerField(help_text="Score from 1-100")
#     common_issues = models.TextField()

#     def affordability_score(self):
#         base = self.reliability_score / 10
#         penalty = 0
#         if self.maintenance_cost_level == 'High': penalty = 3.5
#         elif self.maintenance_cost_level == 'Medium': penalty = 1.5
#         return max(1.0, round(base - penalty, 1))

#     def __str__(self):
#         return f"{self.brand} {self.model_name} ({self.year_category}yr)"
    
# class ContactMessage(models.Model):
#     INQUIRY_CHOICES = [
#         ('General Inquiry', 'General Inquiry'),
#         ('Specific Car Question', 'Specific Car Question'),
#         ('Website Bug Report', 'Website Bug Report'),
#     ]
    
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
#     inquiry_type = models.CharField(max_length=50, choices=INQUIRY_CHOICES, default='General Inquiry')
#     message = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True) # Automatically saves the exact time

#     def __str__(self):
#         return f"{self.name} - {self.inquiry_type}"
    
# from django.db import models
# from django.contrib.auth.models import User

# class Vehicle(models.Model):
#     # Basic Information
#     brand = models.CharField(max_length=100)
#     model_name = models.CharField(max_length=100)
#     year_category = models.IntegerField(help_text="Enter 5 for 5-year, 10 for 10-year old models")
#     price = models.DecimalField(max_digits=10, decimal_places=2)
    
#     # Rubric Requirement: Image and Description
#     image = models.ImageField(upload_to='car_images/', null=True, blank=True)
#     description = models.TextField(blank=True, null=True, help_text="Detailed description of the vehicle.")
    
#     # Specifications
#     trim = models.CharField(max_length=100, blank=True, null=True)
#     common_issues = models.TextField(blank=True, null=True)
#     seats = models.IntegerField(default=5)
#     fuel_type = models.CharField(max_length=50, blank=True, null=True)
#     safety_rating = models.CharField(max_length=50, blank=True, null=True)
#     reliability_score = models.IntegerField(default=0)

#     def __str__(self):
#         return f"{self.brand} {self.model_name} ({self.year_category}yr)"


# class Review(models.Model):
#     # Foreign keys link this review to a specific car and a specific user
#     vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='reviews')
#     user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
#     # Feedback Data
#     rating = models.IntegerField()
#     comment = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         username = self.user.username if self.user else "Guest"
#         return f"{self.rating} Stars by {username} for {self.vehicle.brand}"

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Vehicle(models.Model):
    COST_CHOICES = [('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')]
    YEAR_CHOICES = [(5, '5-Year Old'), (10, '10-Year Old')]
    FUEL_CHOICES = [('Petrol', 'Petrol'), ('Hybrid', 'Hybrid'), ('EV', 'EV')]

    # Basic Information
    brand = models.CharField(max_length=100)
    model_name = models.CharField(max_length=100)
    year_category = models.IntegerField(choices=YEAR_CHOICES, help_text="Enter 5 for 5-year, 10 for 10-year old models")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Image and Description
    image = models.ImageField(upload_to='car_images/', null=True, blank=True)
    description = models.TextField(blank=True, null=True, help_text="Detailed description of the vehicle.")
    
    # Specifications
    trim = models.CharField(max_length=100, blank=True, null=True)
    common_issues = models.TextField(blank=True, null=True)
    seats = models.IntegerField(default=5)
    fuel_type = models.CharField(max_length=50, choices=FUEL_CHOICES, blank=True, null=True)
    safety_rating = models.CharField(max_length=50, blank=True, null=True)
    reliability_score = models.IntegerField(default=0)

    # Comparison / Cost Fields
    maintenance_cost_level = models.CharField(max_length=10, choices=COST_CHOICES, default='Medium')
    avg_annual_maintenance = models.DecimalField(max_digits=10, decimal_places=2, default=500.00)

    def affordability_score(self):
        # Calculates a score based on reliability and maintenance level
        base = self.reliability_score / 10
        penalty = 0
        if self.maintenance_cost_level == 'High': penalty = 3.5
        elif self.maintenance_cost_level == 'Medium': penalty = 1.5
        return max(1.0, round(base - penalty, 1))

    def __str__(self):
        return f"{self.brand} {self.model_name} ({self.year_category}yr)"


class ContactMessage(models.Model):
    INQUIRY_CHOICES = [
        ('General Inquiry', 'General Inquiry'),
        ('Specific Car Question', 'Specific Car Question'),
        ('Website Bug Report', 'Website Bug Report'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    inquiry_type = models.CharField(max_length=50, choices=INQUIRY_CHOICES, default='General Inquiry')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.inquiry_type}"


class Review(models.Model):
    # Foreign keys link this review to a specific car and a specific user
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Feedback Data
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        username = self.user.username if self.user else "Guest"
        return f"{self.rating} Stars by {username} for {self.vehicle.brand}"