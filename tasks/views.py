from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect, render
from .models import Task

def home(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            Task.objects.create(title=title)
        return redirect("/")
    tasks = Task.objects.order_by("-created_at")
    return render(request, "tasks/home.html", {"tasks": tasks})
