from django.shortcuts import render
from .models import House

# Create your views here.

def index(request):
    houses = House.objects.all()
    return render(request, "index.html", context={"houses": houses})

def house_info(request, pk):
    house = House.objects.get(id=pk)
    return render(request, "house_info.html", context={"house": house})