from django.shortcuts import render

# Create your views here.
def temp_view(request):
    return render(request ,'testapp/home.html')
def pyth_view(request):
    return render(request ,'testapp/python.html')