from django.shortcuts import render
from django.views import View
from .forms import ParkingSpaceForm
from django.shortcuts import render,redirect
from django.contrib.auth.mixins import LoginRequiredMixin


class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


class ParkingListView(View):
    def get(self, request):
        return render(request, 'parking_list.html')


class AddParkingView(LoginRequiredMixin,View):
    def get(self, request):
        form = ParkingSpaceForm()
        return render(request,
                      'add_parking.html',
                      {'form': form}
                      )
    def post(self, request):
        form = ParkingSpaceForm(request.POST, request.FILES)

        if form.is_valid():
            parking = form.save(commit=False)
            parking.owner = request.user
            parking.save()

            return redirect('parking_list')

        return render(
            request,
            'add_parking.html',
            {'form': form}
        )