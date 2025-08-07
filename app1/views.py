from django.shortcuts import render
from app1 import views

# Create your views here.
def indexview(request):
    return render(request,'app1/index.html')