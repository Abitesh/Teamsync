from datetime import date

from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect

from .forms import TaskForm
from .models import Task


def task_list(request):
    status_filter = request.GET.get("status")
    search_query = request.GET.get("q")
    completed_filter = request.GET.get("completed")
    due_filter = request.GET.get("due")
    sort_by = request.GET.get("sort")

    tasks = Task.objects.all()

    if status_filter in ["todo", "in_progress", "done"]:
        tasks = tasks.filter(status=status_filter)

    if completed_filter == "done":
        tasks = tasks.filter(completed=True)
    elif completed_filter == "pending":
        tasks = tasks.filter(completed=False)

    today = date.today()
    year = today.year
    month = today.month

    if due_filter == "this_month":
        start = date(year, month, 1)
        if month == 12:
            end = date(year + 1, 1, 1)
        else:
            end = date(year, month + 1, 1)
        tasks = tasks.filter(due_date__gte=start, due_date__lt=end)
    elif due_filter == "next_month":
        if month == 12:
            start = date(year + 1, 1, 1)
            end = date(year + 1, 2, 1)
        else:
            start = date(year, month + 1, 1)
            if month + 1 == 12:
                end = date(year + 1, 1, 1)
            else:
                end = date(year, month + 2, 1)
        tasks = tasks.filter(due_date__gte=start, due_date__lt=end)
    elif due_filter == "past_month":
        if month == 1:
            prev_year = year - 1
            prev_month = 12
        else:
            prev_year = year
            prev_month = month - 1
        start = date(prev_year, prev_month, 1)
        if prev_month == 12:
            end = date(prev_year + 1, 1, 1)
        else:
            end = date(prev_year, prev_month + 1, 1)
        tasks = tasks.filter(due_date__gte=start, due_date__lt=end)
    elif due_filter == "this_year":
        start = date(year, 1, 1)
        end = date(year + 1, 1, 1)
        tasks = tasks.filter(due_date__gte=start, due_date__lt=end)
    elif due_filter == "next_year":
        start = date(year + 1, 1, 1)
        end = date(year + 2, 1, 1)
        tasks = tasks.filter(due_date__gte=start, due_date__lt=end)
    elif due_filter == "past_year":
        start = date(year - 1, 1, 1)
        end = date(year, 1, 1)
        tasks = tasks.filter(due_date__gte=start, due_date__lt=end)
    elif due_filter == "overdue":
        tasks = tasks.filter(due_date__lt=today)

    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) | Q(description__icontains=search_query) | Q(tags__icontains=search_query)
        )

    if sort_by == "title":
        tasks = tasks.order_by("title")
    elif sort_by == "priority":
        tasks = tasks.order_by("priority")
    elif sort_by == "due":
        tasks = tasks.order_by("due_date")
    else:
        tasks = tasks.order_by("due_date", "priority", "-created_at")

    today = date.today()
    for task in tasks:
        if task.due_date:
            task.days_left = (task.due_date - today).days
        else:
            task.days_left = None

    context = {
        "tasks": tasks,
        "status_filter": status_filter,
        "search_query": search_query,
        "completed_filter": completed_filter,
        "due_filter": due_filter,
        "sort_by": sort_by,
    }
    return render(request, "tasks/task_list.html", context)


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})


def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tasks:task_list")
    else:
        form = TaskForm()
    return render(request, "tasks/task_form.html", {"form": form, "title": "Create Task"})


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("tasks:task_detail", pk=task.pk)
    else:
        form = TaskForm(instance=task)
    return render(request, "tasks/task_form.html", {"form": form, "title": "Edit Task"})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("tasks:task_list")
    return render(request, "tasks/task_detail.html", {"task": task, "confirm_delete": True})


def task_toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.completed = not task.completed
        if task.completed:
            task.status = "done"
        task.save()
    return redirect("tasks:task_list")