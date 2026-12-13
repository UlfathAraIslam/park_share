from django.shortcuts import render
from django.views import View


class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


class ParkingListView(View):
    def get(self, request):
        return render(request, 'parking_list.html')


class AddParkingView(View):
    def get(self, request):
        return render(request, 'add_parking.html')