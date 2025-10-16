from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, Category
from .forms import TaskForm

def home(request):
    return redirect('task_list')

def task_list(request):
    tasks = Task.objects.all()
    category_id = request.GET.get('category')
    status = request.GET.get('status')  # "completed" or "pending"
    if category_id:
        tasks = tasks.filter(category_id=category_id)
    if status == 'completed':
        tasks = tasks.filter(completed=True)
    elif status == 'pending':
        tasks = tasks.filter(completed=False)

    categories = Category.objects.all()
    return render(request, 'task/task_list.html', {
        'tasks': tasks,
        'categories': categories,
        'selected_category': int(category_id) if category_id else None,
        'status': status,
    })

def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'task/add_task.html', {'form': form, 'task': None})

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'task/add_task.html', {'form': form, 'task': task})

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'task/confirm_delete.html', {'task': task})
