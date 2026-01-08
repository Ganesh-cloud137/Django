from django.shortcuts import render
from testapp.models import Product
# Create your views here.
def prd_view(request):
    prd_list=Product.objects.all()
    return render(request,'testapp/prod.html',{'list':prd_list}) 