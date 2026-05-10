from django.urls import path
from . import views

# URL patterns for car advisor app
urlpatterns = [
    path("", views.home, name="home"),
    path("cars/", views.cars_list, name="cars"),
    path("compare/", views.compare, name="compare"),
    path("services/", views.services, name="services"),
    path("contact/", views.contact, name="contact"),
    path('add_review/<int:vehicle_id>/', views.add_review, name='add_review'),
    path('admin-report/', views.feedback_report, name='feedback_report'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]