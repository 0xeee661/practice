from django.shortcuts import render
from datetime import date
from django.http import HttpResponse

# Create your views here.

def home(request):
  today = date.today()
  stack = [{"id": "html", "name": "HTML"}, {"id": "css", "name": "CSS"}, 
  {"id": "js", "name": "JS"}, 
  {"id": "python", "name": "Python"}, 
  {"id": "django", "name": "Django"}]

  return render(request, "landing/landing.html", {
      "name": "Ricardo",
      "age": 30,
      "today": today,
      "stack": stack
    })


def stack_details(request, tool):
  return HttpResponse(f"Stack details {tool}")
