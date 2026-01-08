from django.shortcuts import render
from testapp.models import Student
# Create your views here.
def stu_view(request):
    stu_list=Student.objects.all()
    return render(request,'testapp/home.html',{'list':stu_list}) 