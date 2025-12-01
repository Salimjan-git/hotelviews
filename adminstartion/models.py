from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='userprofile')
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
    
    def __str__(self):
        return self.user.username


class Project(models.Model):
    name = models.CharField(max_length=100, unique=True, null=False)
    location = models.CharField(max_length=255)
    developer = models.CharField(max_length=100)
    construction_stage = models.CharField(max_length=100)
    total_floors = models.IntegerField(validators=[MinValueValidator(1)])
    layout_image = models.ImageField(upload_to='layout_images/', null=True, blank=True)  
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True) 
    
    class Meta:
        verbose_name = "Project"
        verbose_name_plural = "Projects"
    
    def __str__(self):
        return self.name


class Apartment(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='apartments')
    floor_number = models.IntegerField(validators=[MinValueValidator(0)])
    unit_number = models.CharField(max_length=10)
    area_sq_ft = models.FloatField(validators=[MinValueValidator(100.0)])
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.0)])
    is_available = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Apartment"
        verbose_name_plural = "Apartments"
        unique_together = ('project', 'unit_number')
    
    def __str__(self):
        return f"{self.project.name} - Unit {self.unit_number}"


class Client(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) 
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    interested_projects = models.ManyToManyField(Project, related_name='interested_clients', blank=True)
    
    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Booking(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='bookings')
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'), 
        ('confirmed', 'Confirmed'), 
        ('cancelled', 'Cancelled')
    ], default='pending')
    
    class Meta:
        verbose_name = "Booking"
        verbose_name_plural = "Bookings"
    
    def __str__(self):
        return f"Booking by {self.client} for {self.apartment}"


class ApartmentLead(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='apartment_leads')
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name='apartment_leads')
    budget = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.0)])
    wants_installment_plan = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[
        ('new', 'New'), 
        ('contacted', 'Contacted'), 
        ('interested', 'Interested'), 
        ('not_interested', 'Not Interested')
    ], default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    lead_source = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Apartment Lead"
        verbose_name_plural = "Apartment Leads"
    
    def __str__(self):
        return f"Lead for {self.apartment} from {self.lead_source}"


class AdminNote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_notes')
    note = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Admin Note"
        verbose_name_plural = "Admin Notes"
    
    def __str__(self):
        return f"Note by {self.user.username} on {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"


class SaleContract(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='sale_contract')
    contract_number = models.CharField(max_length=50, unique=True)
    contract_date = models.DateTimeField(default=timezone.now)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.0)])
    payment_terms = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Sale Contract"
        verbose_name_plural = "Sale Contracts"
    
    def __str__(self):
        return f"Sale Contract for {self.booking}"


class PaymentInstallment(models.Model):
    sale_contract = models.ForeignKey(SaleContract, on_delete=models.CASCADE, related_name='payment_installments')
    installment_number = models.IntegerField(validators=[MinValueValidator(1)])
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.0)])
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=50)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Payment Installment"
        verbose_name_plural = "Payment Installments"
        unique_together = ('sale_contract', 'installment_number')
    
    def __str__(self):
        return f"Installment {self.installment_number} for {self.sale_contract}"


class Hotel(models.Model):
    name = models.CharField(max_length=100, unique=True, null=False)
    location = models.CharField(max_length=255)
    total_rooms = models.IntegerField(validators=[MinValueValidator(1)])
    rating = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])
    description = models.TextField()
    image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)  
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Hotel"
        verbose_name_plural = "Hotels"
    
    def __str__(self):
        return self.name


class RoomType(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='room_types')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.0)])
    total_rooms = models.IntegerField(validators=[MinValueValidator(1)])
    capacity = models.IntegerField(validators=[MinValueValidator(1)])
    has_wifi = models.BooleanField(default=True)
    has_ac = models.BooleanField(default=True)
    has_tv = models.BooleanField(default=True)
    has_bathroom = models.BooleanField(default=True)
    breakfast_included = models.BooleanField(default=False)
    images = models.ImageField(upload_to='room_type_images/', null=True, blank=True)
    
    class Meta:
        verbose_name = "Room Type"
        verbose_name_plural = "Room Types"
        unique_together = ('hotel', 'name')
    
    def __str__(self):
        return f"{self.name} at {self.hotel.name}"


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=10)
    floor = models.IntegerField(validators=[MinValueValidator(0)])
    is_available = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Room"
        verbose_name_plural = "Rooms"
        unique_together = ('hotel', 'room_number')
    
    def __str__(self):
        return f"Room {self.room_number} - {self.hotel.name}"


class RoomBooking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings') 
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='room_bookings')
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.0)])
    booking_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'), 
        ('confirmed', 'Confirmed'), 
        ('cancelled', 'Cancelled')
    ], default='pending')
    
    class Meta:
        verbose_name = "Room Booking"
        verbose_name_plural = "Room Bookings"
    
    def __str__(self):
        return f"Booking for {self.room} by {self.client}"


class HotelReview(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='reviews')
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='hotel_reviews')
    rating = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(5.0)])
    comment = models.TextField()
    review_date = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = "Hotel Review"
        verbose_name_plural = "Hotel Reviews"
    
    def __str__(self):
        return f"Review by {self.client} for {self.hotel.name}"


class HotelLead(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='hotel_leads')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_leads')
    budget_per_night = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.0)])
    wants_breakfast_included = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[
        ('new', 'New'), 
        ('contacted', 'Contacted'), 
        ('interested', 'Interested'),
        ('not_interested', 'Not Interested')
    ], default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    lead_source = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "Hotel Lead"
        verbose_name_plural = "Hotel Leads"
    
    def __str__(self):
        return f"Lead for {self.hotel} from {self.lead_source}"


class AdminHotelNote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_hotel_notes')
    note = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Admin Hotel Note"
        verbose_name_plural = "Admin Hotel Notes"
    
    def __str__(self):
        return f"Note by {self.user.username} on {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"


class HotelPaymentInstallment(models.Model):
    room_booking = models.ForeignKey(RoomBooking, on_delete=models.CASCADE, related_name='hotel_payment_installments')
    installment_number = models.IntegerField(validators=[MinValueValidator(1)])
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.0)])
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=50)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Hotel Payment Installment"
        verbose_name_plural = "Hotel Payment Installments"
        unique_together = ('room_booking', 'installment_number')
    
    def __str__(self):
        return f"Installment {self.installment_number} for {self.room_booking}"


class CleaningSchedule(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='cleaning_schedules')
    scheduled_date = models.DateField()
    scheduled_time = models.TimeField()
    cleaner_name = models.CharField(max_length=100)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Cleaning Schedule"
        verbose_name_plural = "Cleaning Schedules"
        unique_together = ('room', 'scheduled_date')
    
    def __str__(self):
        return f"Cleaning Schedule for Room {self.room.room_number} on {self.scheduled_date}"


class MaintenanceRequest(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='maintenance_requests')
    request_date = models.DateTimeField(default=timezone.now)
    issue_description = models.TextField()
    is_resolved = models.BooleanField(default=False)
    resolved_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Maintenance Request"
        verbose_name_plural = "Maintenance Requests"
    
    def __str__(self):
        return f"Maintenance Request for Room {self.room.room_number} - {'Resolved' if self.is_resolved else 'Pending'}"


class HotelAdminNote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hotel_admin_notes')
    note = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Hotel Admin Note"
        verbose_name_plural = "Hotel Admin Notes"
    
    def __str__(self):
        return f"Note by {self.user.username} on {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
    
class ApartmentBooking(models.Model):
    apartment = models.ForeignKey(Apartment, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled')
    ], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)