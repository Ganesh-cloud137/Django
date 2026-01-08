from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Hello_view(request):
    return HttpResponse("<a href='https://www.w3schools.com/TAgs/tag_img.asp'>Welcome to Django</a>")
def temp_view(request):
    name='AAA'
    marks=99
    rollno=111
    mydict={'name': name,'marks':marks,'rollno':rollno}
    return render(request,'Home.html',context=mydict)

def pyth_view(request):
    Topic1='Introduction: History, features, applications, environment setup.'
    Topic2='Basic Syntax: Variables, data types (numbers, strings, booleans), operators (arithmetic, comparison, logical, assignment), comments.'
    Topic3='Control Flow: Conditional statements (if-else, elif), loops (for, while), break, continue, pass, match-case.'
    Topic4='Functions: Defining and calling functions, arguments (positional, keyword, default), scope (local, global), lambda functions.'
    ydixt={'Topic1':Topic1,'Topic2':Topic2,'Topic3':Topic3,'Topic4':Topic4}
    return render( request,'python.html',context=ydixt)
                