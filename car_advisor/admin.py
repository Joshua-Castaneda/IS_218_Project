from django.contrib import admin
from .models import Vehicle, ContactMessage, Review

admin.site.register(Vehicle)
admin.site.register(Review)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'inquiry_type', 'created_at')
    readonly_fields = ('created_at',)
    list_filter = ('inquiry_type', 'created_at')