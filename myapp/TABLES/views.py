from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from django.contrib.auth.decorators import login_required
from django.utils import timezone

# Create your views here.
@login_required(login_url='users:login')
def todo_table(request):
    todo = Todo.objects.filter(user=request.user).order_by('-date_created')
    return render(request,'tables/todo_table.html', {'todo':todo})

@login_required(login_url='users:login')
def add_task(request):
    if request.method=="POST":
        task_text = request.POST.get("task")
        if task_text:
            Todo.objects.create(user=request.user,task=task_text, status=False, date_created=timezone.now())
    return redirect("tables:todo_table")

@login_required(login_url='users:login')
def update_status(request, pk):
    task = get_object_or_404(Todo, pk=pk, user = request.user)
    if request.method == "POST":
        if not task.status:
            task.status = True
            task.date_completed = timezone.now()
        else:
            task.status = False
            task.date_completed = None
        task.save()

    return redirect('tables:todo_table')

def delete_task(request, pk):
    task = get_object_or_404(Todo, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('tables:todo_table')  