from django.shortcuts import render , redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate , login , logout
from django.contrib import messages
from .forms import StudentForm




# Create your views here.
    
def home (request):
    return render(request, 'main/home.html')

def inbox (request):
    return render(request, 'main/inbox.html')


def sigup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username= username).exists():
           messages.error(request , 'Username Already exist')
           return  redirect('signup')
        user = User.objects.create_user(username=username , password= password)
        user.save()
        messages.success(request , 'Account create successfully')
        return redirect('login')

    return render(request , 'main/signup.html')  

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate( request , username= username , password = password )
        if user is not None:
            login(request, user)
            return  redirect('home')
        else:
            messages.error(request , 'Invalid username and password')
            return redirect('login')
        
    return  render(request, 'main/login.html')


def student_form(request):
    if request.method == 'POST':
       form = StudentForm(request.POST)
       if form.is_valid():
           form.save()
           return redirect('success')
    else:
        form = StudentForm()

    return render(request , 'main/studnet_form.html', {'form':form})
       
def success(request):
    return render(request, 'main/success.html')       





