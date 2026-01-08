from django.shortcuts import render
# from django.http import HttpResponse
from .models import student
from .forms import StudentForm
# Create your views here.
# def Hii_view(request):
#     return HttpResponse("<h2>This is Hii View</h2>")
# def Hello_view(request):
#     return HttpResponse("<h2>This is Hello View</h2>")
# def temp_view(request):
#     name='AAA'
#     rollno=111
#     marks=95.5
#     mydict={'name':name,'rollno':rollno,'marks':marks}
#     return render(request,'home.html',context=mydict)
# def pyth_view(request):
#     Topic1='Introduction: History, features, applications, environment setup.'
#     Topic2='Basic Syntax: Variables, data types (numbers, strings, booleans), operators (arithmetic, comparison, logical, assignment), comments.'
#     Topic3='Control Flow: Conditional statements (if-else, elif), loops (for, while), break, continue, pass, match-case.'
#     Topic4='Functions: Defining and calling functions, arguments (positional, keyword, default), scope (local, global), lambda functions.'
#     ydixt={'Topic1':Topic1,'Topic2':Topic2,'Topic3':Topic3,'Topic4':Topic4}
#     return render(request, 'python.html',context=ydixt)\

# def temp(request):
#     return render(request,'home.html')
# def pyth(request):
#     return render(request,'python.html')
def stu_view(request):
    stu_list=student.objects.all()
    return render(request,'student.html',{'list':stu_list})
def stud_form(request):
    student_form=StudentForm()
    print('get request')
    if request.method=='POST':
        student_form=StudentForm(request.POST)
        if student_form.is_valid():
            student_form.save()
            return stu_view(request)
    return render(request,'form.html',{'form':student_form})