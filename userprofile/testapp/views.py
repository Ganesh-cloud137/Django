from django.shortcuts import render,redirect
from .forms import UserProfileForm

# Create your views here.
def register (request):
    if request.method=='POST':
        form = UserProfileForm(request.POST, request.FILES)
        if form.is_valid():
            data=form.save(commit=False)
            data.skills=",".join(form.cleaned_data['skills'])
            data.save()
            return redirect('/success')
    else:
        form=UserProfileForm()

    return render(request ,'register.html' ,{'form':form})

def success(request):
    return render(request,'success.html')