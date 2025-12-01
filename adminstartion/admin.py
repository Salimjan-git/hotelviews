from django.contrib import admin
from .models import *

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    list_filter = ['created_at']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'developer', 'total_floors', 'created_by']
    list_filter = ['developer', 'construction_stage']
    search_fields = ['name', 'location']

@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ['project', 'unit_number', 'floor_number', 'area_sq_ft', 'price', 'is_available']
    list_filter = ['project', 'is_available']
    search_fields = ['unit_number', 'project__name']

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone_number']
    search_fields = ['first_name', 'last_name', 'email']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['client', 'apartment', 'booking_date', 'status']
    list_filter = ['status', 'booking_date']
    search_fields = ['client__first_name', 'client__last_name', 'apartment__unit_number']

@admin.register(ApartmentLead)
class ApartmentLeadAdmin(admin.ModelAdmin):
    list_display = ['client', 'apartment', 'budget', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['client__first_name', 'apartment__unit_number']

@admin.register(AdminNote)
class AdminNoteAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['note']

@admin.register(SaleContract)
class SaleContractAdmin(admin.ModelAdmin):
    list_display = ['contract_number', 'booking', 'total_amount', 'contract_date']
    list_filter = ['contract_date']
    search_fields = ['contract_number']

@admin.register(PaymentInstallment)
class PaymentInstallmentAdmin(admin.ModelAdmin):
    list_display = ['sale_contract', 'installment_number', 'amount', 'payment_date', 'is_paid']
    list_filter = ['is_paid', 'payment_date']
    search_fields = ['sale_contract__contract_number']

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'total_rooms', 'rating', 'created_by']
    list_filter = ['rating']
    search_fields = ['name', 'location']

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ['hotel', 'name', 'price_per_night', 'capacity']
    list_filter = ['hotel']
    search_fields = ['name', 'hotel__name']

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['hotel', 'room_number', 'room_type', 'floor', 'is_available']
    list_filter = ['hotel', 'is_available']
    search_fields = ['room_number', 'hotel__name']

@admin.register(RoomBooking)
class RoomBookingAdmin(admin.ModelAdmin):
    list_display = ['client', 'room', 'check_in_date', 'check_out_date', 'status']  # ✅ room_type ба room иваз шуд
    list_filter = ['status', 'check_in_date']
    search_fields = ['client__first_name', 'client__last_name', 'room__room_number']

@admin.register(HotelReview)
class HotelReviewAdmin(admin.ModelAdmin):
    list_display = ['hotel', 'client', 'rating', 'review_date']
    list_filter = ['rating', 'review_date']
    search_fields = ['hotel__name', 'client__first_name']

@admin.register(HotelLead)
class HotelLeadAdmin(admin.ModelAdmin):
    list_display = ['client', 'hotel', 'budget_per_night', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['client__first_name', 'hotel__name']

@admin.register(AdminHotelNote)
class AdminHotelNoteAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['note']

@admin.register(HotelPaymentInstallment)
class HotelPaymentInstallmentAdmin(admin.ModelAdmin):
    list_display = ['room_booking', 'installment_number', 'amount', 'payment_date', 'is_paid']
    list_filter = ['is_paid', 'payment_date']
    search_fields = ['room_booking__room__room_number']

@admin.register(CleaningSchedule)
class CleaningScheduleAdmin(admin.ModelAdmin):
    list_display = ['room', 'scheduled_date', 'scheduled_time', 'cleaner_name', 'is_completed']
    list_filter = ['is_completed', 'scheduled_date']
    search_fields = ['room__room_number', 'cleaner_name']

@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    list_display = ['room', 'request_date', 'is_resolved']
    list_filter = ['is_resolved', 'request_date']
    search_fields = ['room__room_number']

@admin.register(HotelAdminNote)
class HotelAdminNoteAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['note']