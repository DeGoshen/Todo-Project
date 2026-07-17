from django.shortcuts import render, redirect #Render is used to return or return template files as response e.g. html file
from django.http import HttpResponse
import datetime
from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from multiprocessing import context
from urllib import request
from .forms import TaskForm,RegisterForm
from .models import Task

# Create your views here.
def register_view(request):
    if request.user.is_authenticated:
        messages.warning(request, 'Already Signed In!! ')
        return redirect("home")
    
    form = RegisterForm()
    errors = None
    if request.method =="POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            
            user = authenticate(request, username=username,password = password )
            if user is not None:
                login(request, user)
                messages.success(request, "Account Created and Login Successful")
                return redirect("home")
            else:
                errors = form.errors.as_data()
                messages.error(request, errors)
                return redirect("login") 
        else:
            errors = form.errors.as_data()
            messages.error(request, errors)
            return redirect("register")
          

    context = {
        'form':form,
        'errors':errors
    }
    return render(request,"register.html", context) 

@login_required (login_url='login')
def home(request):
    date = datetime.datetime.now()
    h =int(date.strftime("%H"))
    
    msg = "Good "
    if h < 12:
        msg += 'Morning'
    elif h < 16:
        msg += 'Afternoon'
    elif h < 18:
        msg += 'Night'
    else:
        msg += 'Night'
    Greeting = f'{msg}! DeGoshenEnergy'
    
    tasks = Task.objects.all().order_by('-created_at')  # Fetch all tasks from the database using the Task model
    
    # tasks = [
    #     {'id': 1, 'text': 'Cook rice and stew', 'done': True},
    #     {'id': 2, 'text': 'Wash clothes', 'done': False},
    #     {'id': 3, 'text': "Family get together", 'done': True},
    #     {'id': 4, 'text': 'Hit the gym', 'done': False},
    #     {'id': 5, 'text': 'Practice Django', 'done': True},
    #     {'id': 6, 'text': 'Netflix and chill', 'done': False},
    # ]
    
    # username = 'DeGoshenEnergy'
    context = {
        'Greeting' : Greeting,
        'tasks' : tasks
    }
    return render(request, "home.html", context)

def login_view(request):
    if request.user.is_authenticated:
        messages.success(request, "Authentication Successful")
        return redirect("home")
     
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
      
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
          login(request, user)
          messages.success(request, "Login successfully!")
          return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")
    return render(request, "login.html")   
     
def logout_view(request) :
    #  user=request.user
    logout(request)
    messages.success(request, "Logout Successful!")
    return redirect ("login")  
  
@login_required(login_url="login")
def add_task(request):
    forms = TaskForm()
    if request.method == 'POST':
        forms = TaskForm(request.POST)
        #===========================#
        # Check for form validation #
        #===========================#
        if forms.is_valid():
            instance = forms.save(commit=False)
            instance.user = request.user
            instance.save()
            messages.success(request, "Task Added Successfully!")
        
        # title = request.POST.get('title')
        # due_time = request.POST.get('due_time')
        # # Create a new Task object and save it to the database
        # task = Task.objects.create(
        #     title=title, 
        #     due_time=due_time
        # )
        # task.save()
            return redirect('home')
        else:
            errors = forms.errors.as_data()
            messages.error(request, 'errors')
            return redirect('add_task')
    
    context = {
        'forms': forms
    }
    return render(request, 'add_task.html', context)
  
@login_required(login_url="login")
def filter_tasks(request, foo):
    if foo == "true":
        tasks = Task.objects.filter(done=True, user=request.user).order_by('-created_at')
    elif foo == "false":
        tasks = Task.objects.filter(done=False, user=request.user).order_by('-created_at')
    else:
        tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'tasks': tasks
    }
    return render(request, 'home.html', context)
  
@login_required(login_url="login")  
def update_task(request, pk):           #pk = primary key, which may be id (task_id)
    # task = Task.objects.get(id=pk)
    task = get_object_or_404(Task, id=pk, user=request.user)
    form = TaskForm(instance=task)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Task Updated Successfully!")
            return redirect ('home')
        else:
            errors = form.errors.as_data()
            messages.error(request, 'errors')
            return redirect('task', pk=pk)
    context = {
        'tasks': task,
        'form': form
    }
    return render(request, 'update_task.html', context)


@login_required(login_url="login")
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.delete()
    messages.success(request, "Task Deleted")
    return redirect ("home")



   
    
#         # title = request.POST.get('title')
#         # done = request.POST.get('done')      
#         # due_time = request.POST.get('due_time')
#     # # return HttpResponse('<h1>Welcome to DeGoshen Energy Resource\'s Website</h1>')
#     # return render(request, 'home.html', context)

                  
# def login(request):
#     return render(request, 'login.html')

# def add_task(request):
#     forms = TaskForm()
#     if request.method == 'POST':
#         forms = TaskForm(request.POST)
        
            
      


        
#         # #=== ==============================#
#         # # ASSIGN VALUES TO EACH TEXT #
#         # #=================================#        
#         # task.title = title
#         # if done:
#         #     task.done = True
#         # else:
#         #     task.done = False
#         # if due_time:
#         #     task.due_time = due_time
        
        
#         # #Save Tasks
#         # task.save()
        
#     context = {
#         'task': task,
#         'form':form
#     }
#     return render(request, 'update_task.html', context)
