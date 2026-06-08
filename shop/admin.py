from django.contrib import admin
from .models import Category, Product, Booking

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Booking) # Now you can see bookings in /admin