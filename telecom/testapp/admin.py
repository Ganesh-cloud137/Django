from django.contrib import admin
from .models import student
# Register your models here.
class StudentForm(admin.ModelAdmin):
    list_display=['name','marks','rollno']
    
admin.site.register(student,StudentForm)