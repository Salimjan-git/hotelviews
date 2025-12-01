from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='adminstartion/login.html'), name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('profile/', views.user_profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    
    path('about/', views.about, name='about'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('search/', views.search, name='search'),
    
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('projects/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('projects/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),
    
    path('apartments/<int:pk>/', views.apartment_detail, name='apartment_detail'),
    path('apartments/<int:pk>/book/', views.apartment_booking, name='apartment_booking'),
    
    path('hotels/', views.HotelListView.as_view(), name='hotel_list'),
    path('hotels/<int:pk>/', views.HotelDetailView.as_view(), name='hotel_detail'),
    path('hotels/create/', views.HotelCreateView.as_view(), name='hotel_create'),
    path('hotels/<int:pk>/update/', views.HotelUpdateView.as_view(), name='hotel_update'),
    path('hotels/<int:pk>/delete/', views.HotelDeleteView.as_view(), name='hotel_delete'),
    
    path('room-types/<int:pk>/', views.room_type_detail, name='room_type_detail'),
    path('hotels/<int:hotel_pk>/book/', views.room_booking, name='room_booking'),
    
    path('bookings/', views.booking_list, name='booking_list'),
    path('bookings/overview/', views.booking_overview, name='booking_overview'),
    path('booking/success/', views.booking_success, name='booking_success'),
    
    path('apartments/<int:pk>/lead/', views.apartment_lead_create, name='apartment_lead_create'),
    path('leads/apartments/', views.apartment_lead_list, name='apartment_lead_list'),
    path('leads/hotels/', views.hotel_lead_list, name='hotel_lead_list'),
    path('lead/success/', views.lead_success, name='lead_success'),
    
    path('contracts/', views.contract_overview, name='contract_overview'),
    path('contracts/<int:pk>/', views.sale_contract_detail, name='sale_contract_detail'),
    path('contracts/<int:pk>/payments/', views.payment_installment_list, name='payment_installment_list'),
    
    path('admin/hotel-payments/', views.hotel_payment_installment_list, name='hotel_payment_installment_list'),
    path('admin/cleaning-schedule/', views.cleaning_schedule_list, name='cleaning_schedule_list'),
    path('admin/maintenance-requests/', views.maintenance_request_list, name='maintenance_request_list'),
    
    path('hotels/<int:pk>/review/', views.hotel_review, name='hotel_review'),
    path('hotels/<int:pk>/reviews/', views.hotel_review_list, name='hotel_review_list'),
]