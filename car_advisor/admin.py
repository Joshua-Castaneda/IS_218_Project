from django.contrib import admin
from .models import Vehicle, ContactMessage, Review

# Register models for admin panel
admin.site.register(Vehicle)
admin.site.register(Review)

# Custom admin for contact messages, allows admins to add filters and display options
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'inquiry_type', 'created_at')
    readonly_fields = ('created_at',)  # Preventd accidental timestamp changes
    list_filter = ('inquiry_type', 'created_at')