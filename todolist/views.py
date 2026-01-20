from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task
from .forms import Task_Details_form

# Create your views here.
def Get_form(request):
    if request.method == "POST":
        form = Task_Details_form(request.POST) # create a form instance and populate it with data from the request: means form with data in it which we gave 
        if form.is_valid():
            name = form.cleaned_data['Task_name']
            details = form.cleaned_data['Description']
            status = form.cleaned_data['Status']

            Task.objects.create(Task_name=name, Description=details, Status=status)
            return redirect("todolist:index")
        
    else:
        form = Task_Details_form()

    return render(request, "todolist/addtask.html", {
        "form": form
    })

def index(request):
    Tasks = Task.objects.all()
    context = {"Tasks": Tasks}
    return render (request, "todolist/index.html", context)

def details(request, task_id):
    latest_task = Task.objects.get(id=task_id)
    return render (request, "todolist/task-details.html", {
        'taskinfo':latest_task,
    })

def edit(request, task_id):
    get_task = Task.objects.get(id=task_id)
    edit_delete = Task.objects.get(id=task_id)

    if request.method == "POST":
        get_task.Task_name = request.POST.get("Task_name")
        get_task.Description = request.POST.get("Description")
        get_task.Status = request.POST.get("status_check")

        get_task.save()
        
        if get_task.Status == "True":                
            return redirect("todolist:delete_task", task_id=task_id, )

        else:
            return redirect("todolist:index")
    else:
        pass

    return render(request, "todolist/task-edit.html", {
        "get_task": get_task,
        "edit_delete": edit_delete
    })

def delete_task(request, task_id):

    delete = Task.objects.get(id=task_id)

    if request.method == "POST":
        delete.delete()

        return redirect("todolist:index")
    return render (request, "todolist/delete_task.html", {
        "delete_task": delete,
    })