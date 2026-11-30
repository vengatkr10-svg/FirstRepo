from django.shortcuts import render,redirect
from django.contrib.auth import login,logout
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

def sign_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login (request,user)
            return redirect('dashboard')
    else:
        form=UserCreationForm()
    return render(request,'accounts/sign.html',{'form':form})

# LOGIN    

def login_view(request):
    if request.method=='POST':
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('dashboard')
    else:
        form=AuthenticationForm()
    return render(request,'accounts/login.html',{'form':form})

# DASHBOARD

# Dashboard
@login_required(login_url='login')
def dashboard(request):

    return render(request, 'accounts/dashboard.html')

# LOGOUT
@require_POST
def logout_view(request):
    logout (request)
    return redirect('login')

# Create your views here.
