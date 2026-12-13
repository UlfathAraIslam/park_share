from django.urls import path
from .views import HomeView, ParkingListView, AddParkingView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('parking/', ParkingListView.as_view(), name='parking_list'),
    path('parking/add/', AddParkingView.as_view(), name='add_parking'),
]