from django.shortcuts import render
from testapp.forms import StudentForm
from testapp.models import Student
# Create your views here.
def stu_view(request):
    stu_list=Student.objects.all()
    return render(request,'testapp/home.html',{'list':stu_list})
def student_view(request):
    student_form=StudentForm()
    print('get request')
    if request.method=='POST':
        student_form=StudentForm(request.POST)
        if student_form.is_valid():
           student_form.save()
           return stu_view(request) 
    return render(request,'testapp/studentForm.html',{'form':student_form})