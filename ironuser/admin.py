from django.contrib import admin

# Register your models here.

from .models import *
# Register your models here.
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'event', 'number_of_tickets', 'status', 'booked_at')
    list_filter = ('status', 'event')
    search_fields = ('name', 'email')

admin.site.register(Booking, BookingAdmin)