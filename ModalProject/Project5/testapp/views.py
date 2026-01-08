from django.shortcuts import render
from testapp.forms import StudentForm
# Create your views here.
def student_view(request):
    student_form=StudentForm()
    return render(request,'testapp/studentForm.html',{'form':student_form})