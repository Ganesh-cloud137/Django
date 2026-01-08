from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView,ListView,CreateView,DetailView,UpdateView,DeleteView
from django.http import HttpResponse
from testapp.models import Student
from django.urls import reverse_lazy
# Create your views here.
class HelloView(View):
    def get(self,request,*args,**kwargs):
        return HttpResponse("<h2>Response from class based view</h2>")
    
class TempView(TemplateView):
    template_name='testapp/Hello.html'

class Student_List_View(ListView):
    model=Student

class Student_Create_View(CreateView):
    model=Student
    fields='__all__'
    
class Student_Detail_View(DetailView):
    model=Student

class Student_Update_View(UpdateView):
    model=Student
    fields=('name','marks')

class Student_Delete_View(DeleteView):
    model=Student
    success_url=reverse_lazy('list')

