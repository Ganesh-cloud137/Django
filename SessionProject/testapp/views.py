from django.shortcuts import render

# Create your views here.
def name_view(request):
    return render(request,'name.html')

def age_view(request):
    name=request.GET['uname']
    request.session['uname']=name
    response=render(request,'age.html',{'name':name})
    return response

def qual_view(request):
    age=request.GET['uage']
    request.session['uage']=age
    response=render(request,'qual.html')
    return response
def res_view(request):
    qual=request.GET['qual']
    name=request.session.get('uname')
    age=request.session.get('uage')
    return render(request,'result.html',{'name':name,'age':age,'qual':qual})