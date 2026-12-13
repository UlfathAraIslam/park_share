from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def parking_list(request):
    return render(request, 'parking_list.html')

def add_parking(request):
    return render(request, 'add_parking.html')