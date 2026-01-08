from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Hello_view(request):
    return HttpResponse("<h2>Welcome to Django World!</h2>")
def Hii_view(request):
    return HttpResponse("<h2>Hii Ready to move!</h2>")