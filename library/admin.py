from django.contrib import admin
from .models import Registration,Order

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'location')
    search_fields = ('name', 'email', 'location')
    list_filter = ('location', 'age')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'payment_method', 'created_at')
    search_fields = ('name', 'phone')
    list_filter = ('payment_method', 'created_at')