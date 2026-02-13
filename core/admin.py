from django.contrib import admin

# Register your models here.
from .models import Vehicle, Product

admin.site.register(Vehicle)
admin.site.register(Product)
from .models import Vehicle, Product, Service, Booking

admin.site.register(Service)
admin.site.register(Booking)
