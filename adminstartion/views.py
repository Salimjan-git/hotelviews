from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.db.models import Q
from .models import *
from .forms import CustomUserCreationForm, UserProfileForm, ProjectForm, HotelForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'adminstartion/register.html', {'form': form})

def custom_logout(request):
    if request.method == "POST":
        logout(request)
        return redirect('home')  
    return render(request, 'adminstartion/logout.html')

def user_profile(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.userprofile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user.userprofile)
    return render(request, 'adminstartion/profile.html', {'form': form})

def profile_edit(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.userprofile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user.userprofile)
    return render(request, 'adminstartion/profile_edit.html', {'form': form})

def home(request):
    project = Project.objects.all()
    hotel = Hotel.objects.all()
    return render(request, 'adminstartion/home.html', {'project': project, 'hotel': hotel})

def about(request):
    return render(request, 'adminstartion/about.html')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    total_projects = Project.objects.count()
    total_hotels = Hotel.objects.count()
    total_users = User.objects.count()
    context = {
        'total_projects': total_projects,
        'total_hotels': total_hotels,
        'total_users': total_users,
    }
    return render(request, 'adminstartion/dashboard.html', context)

def search(request):
    query = request.GET.get('q')
    projects = Project.objects.filter(
        Q(name__icontains=query) | Q(description__icontains=query)
    )
    hotels = Hotel.objects.filter(
        Q(name__icontains=query) | Q(location__icontains=query)
    )
    return render(request, 'adminstartion/search_results.html', {'projects': projects, 'hotels': hotels, 'query': query})

class ProjectListView(ListView):
    model = Project
    template_name = 'adminstartion/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10
    ordering = ['-id']

class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'adminstartion/project_form.html'
    success_url = '/projects/'
    
class ProjectUpdateView(UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'adminstartion/project_form.html'
    success_url = '/projects/'
    
class ProjectDeleteView(DeleteView):
    model = Project
    template_name = 'adminstartion/project_confirm_delete.html'
    success_url = '/projects/'
    
class ProjectDetailView(DetailView):
    model = Project
    template_name = 'adminstartion/project_detail.html'
    context_object_name = 'project'

class HotelListView(ListView):
    model = Hotel
    template_name = 'adminstartion/hotel_list.html'
    context_object_name = 'hotels'
    paginate_by = 10
    ordering = ['-id']
    
class HotelCreateView(CreateView):
    model = Hotel
    form_class = HotelForm
    template_name = 'adminstartion/hotel_form.html'
    success_url = '/hotels/'

class HotelUpdateView(UpdateView):
    model = Hotel
    form_class = HotelForm
    template_name = 'adminstartion/hotel_form.html'
    success_url = '/hotels/'
    
class HotelDeleteView(DeleteView):
    model = Hotel
    template_name = 'adminstartion/hotel_confirm_delete.html'
    success_url = '/hotels/'
    
class HotelDetailView(DetailView):
    model = Hotel
    template_name = 'adminstartion/hotel_detail.html'
    context_object_name = 'hotel'

def apartment_detail(request, pk):
    apartment = get_object_or_404(Apartment, pk=pk)
    return render(request, 'adminstartion/apartment_detail.html', {'apartment': apartment})

def apartment_booking(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    apartment = get_object_or_404(Apartment, pk=pk)
    if request.method == 'POST':
        preferred_date = request.POST.get('preferred_date')
        preferred_time = request.POST.get('preferred_time')
        notes = request.POST.get('notes', '')
        booking = ApartmentBooking.objects.create(
            apartment=apartment,
            user=request.user,
            preferred_date=preferred_date,
            preferred_time=preferred_time,
            notes=notes
        )
        return redirect('booking_success')
    return render(request, 'adminstartion/apartment_booking.html', {'apartment': apartment})

def room_type_detail(request, pk):
    room_type = get_object_or_404(RoomType, pk=pk)
    return render(request, 'adminstartion/room_type_detail.html', {'room_type': room_type})

def room_booking(request, hotel_pk):
    if not request.user.is_authenticated:
        return redirect('login')
    hotel = get_object_or_404(Hotel, pk=hotel_pk)
    room_type_pk = request.GET.get('room_type')
    selected_room_type = None
    if room_type_pk:
        selected_room_type = get_object_or_404(RoomType, pk=room_type_pk, hotel=hotel)
    if request.method == 'POST':
        room_type_pk = request.POST.get('room_type')
        check_in = request.POST.get('check_in')
        check_out = request.POST.get('check_out')
        guests = request.POST.get('guests')
        special_requests = request.POST.get('special_requests', '')
        room_type = get_object_or_404(RoomType, pk=room_type_pk)
        from datetime import datetime
        check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
        check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
        days = (check_out_date - check_in_date).days
        total_amount = days * room_type.price_per_night
        booking = RoomBooking.objects.create(
            room_type=room_type,
            user=request.user,
            check_in_date=check_in,
            check_out_date=check_out,
            guest_count=guests,
            special_requests=special_requests,
            total_amount=total_amount
        )
        return redirect('booking_success')
    return render(request, 'adminstartion/room_booking.html', {
        'hotel': hotel,
        'selected_room_type': selected_room_type
    })

def booking_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    apartment_bookings = ApartmentBooking.objects.filter(user=request.user).select_related('apartment')
    room_bookings = RoomBooking.objects.filter(user=request.user).select_related('room_type')
    bookings = list(apartment_bookings) + list(room_bookings)
    bookings.sort(key=lambda x: x.created_at, reverse=True)
    return render(request, 'adminstartion/booking_list.html', {'bookings': bookings})

def booking_overview(request):
    if not request.user.is_authenticated:
        return redirect('login')
    apartment_bookings = ApartmentBooking.objects.select_related('apartment', 'user')
    room_bookings = RoomBooking.objects.select_related('room_type', 'user')
    bookings = list(apartment_bookings) + list(room_bookings)
    bookings.sort(key=lambda x: x.created_at, reverse=True)
    return render(request, 'adminstartion/booking_overview.html', {'bookings': bookings})

def apartment_lead_create(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    apartment = get_object_or_404(Apartment, pk=pk)
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        message = request.POST.get('message')
        lead = ApartmentLead.objects.create(
            apartment=apartment,
            full_name=full_name,
            phone=phone,
            email=email,
            message=message,
            user=request.user
        )
        return redirect('lead_success')
    return render(request, 'adminstartion/apartment_lead_create.html', {'apartment': apartment})

def apartment_lead_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.is_staff:
        leads = ApartmentLead.objects.select_related('apartment', 'user').order_by('-created_at')
    else:
        leads = ApartmentLead.objects.filter(user=request.user).select_related('apartment').order_by('-created_at')
    return render(request, 'adminstartion/apartment_lead_list.html', {'leads': leads})

def hotel_lead_list(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.is_staff:
        leads = HotelLead.objects.select_related('hotel', 'user', 'room_type').order_by('-created_at')
    else:
        leads = HotelLead.objects.filter(user=request.user).select_related('hotel', 'room_type').order_by('-created_at')
    return render(request, 'adminstartion/hotel_lead_list.html', {'leads': leads})

def contract_overview(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.user.is_staff:
        contracts = SaleContract.objects.select_related('client', 'apartment', 'hotel').order_by('-created_at')
    else:
        contracts = SaleContract.objects.filter(client=request.user).select_related('apartment', 'hotel').order_by('-created_at')
    return render(request, 'adminstartion/contract_overview.html', {'contracts': contracts})

def sale_contract_detail(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    contract = get_object_or_404(SaleContract, pk=pk)
    return render(request, 'adminstartion/sale_contract_detail.html', {'contract': contract})

def payment_installment_list(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    contract = get_object_or_404(SaleContract, pk=pk)
    installments = contract.installments.all()
    total_paid = sum(installment.amount for installment in installments if installment.status == 'paid')
    remaining_amount = contract.total_amount - total_paid
    context = {
        'contract': contract,
        'installments': installments,
        'total_paid': total_paid,
        'remaining_amount': remaining_amount
    }
    return render(request, 'adminstartion/payment_installment_list.html', context)

def hotel_payment_installment_list(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('home')
    installments = HotelPaymentInstallment.objects.select_related('booking', 'booking__user').order_by('-due_date')
    return render(request, 'adminstartion/hotel_payment_installment_list.html', {'installments': installments})

def cleaning_schedule_list(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('home')
    schedules = CleaningSchedule.objects.select_related('room', 'staff').order_by('cleaning_date')
    return render(request, 'adminstartion/cleaning_schedule_list.html', {'schedules': schedules})

def maintenance_request_list(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('home')
    requests = MaintenanceRequest.objects.select_related('room', 'hotel').order_by('-created_at')
    return render(request, 'adminstartion/maintenance_request_list.html', {'requests': requests})

def hotel_review(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    hotel = get_object_or_404(Hotel, pk=pk)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        title = request.POST.get('title')
        comment = request.POST.get('comment')
        review = HotelReview.objects.create(
            hotel=hotel,
            user=request.user,
            rating=rating,
            title=title,
            comment=comment
        )
        return redirect('hotel_detail', pk=hotel.pk)
    return render(request, 'adminstartion/hotel_review.html', {'hotel': hotel})

def hotel_review_list(request, pk):
    hotel = get_object_or_404(Hotel, pk=pk)
    reviews = hotel.reviews.select_related('user').order_by('-created_at')
    return render(request, 'adminstartion/hotel_review_list.html', {
        'hotel': hotel,
        'reviews': reviews
    })

def booking_success(request):
    return render(request, 'adminstartion/booking_success.html')

def lead_success(request):
    return render(request, 'adminstartion/lead_success.html')