from django.shortcuts import render,redirect
from django.http import HttpRequest
from django.contrib import messages
from django.contrib.auth import logout , login
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm

def register_user(request : HttpRequest):
    if request.method == "POST":
        form = RegisterForm(data = request.POST)
        if form.is_valid():
            form.save
            messages.success(request , message='Akkaunt muvaffaqiyatli ochildi')
            return redirect('login')
        
    else:
        form = RegisterForm()

    context = {'form' : form}

    return render(request , 'user/register.html' , context)

@login_required(login_url='login')
def logout_user(request : HttpRequest):
    logout(request)
    messages.warning(request , "Siz akkauntdan chiqib ketdingiz")
    return redirect('login')



