from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse

# Create your views here.
days_of_the_week = {
  "monday": "First day of the week",
  "tuesday": "Second day of the week",
  "wednesday": "Third day of the week",
  "thursday": "Fourth day of the week",
  "friday": "Fifth day of the week",
  "saturday": "Sixth day of the week",
  "sunday": "Seventh day of the week"
}

def index(request):
  days = list(days_of_the_week.keys())
  days_html_list = ""
  for day in days:
    redirect_path = reverse("week_days", args=[day])
    days_html_list += f"<li><h1><a href='{redirect_path}'>{day}</a></h1></li>"

  days_ol = f"<ol>{days_html_list}</ol>"
  return HttpResponse(days_ol)


def week_days_with_number(request, day):
    days = list(days_of_the_week.keys())
    if(day > len(days)):
      return HttpResponse("Day not found")

    redirect_day = days[day - 1]
    redirect_path = reverse("week_days", args=[redirect_day])
    return HttpResponseRedirect(redirect_path)

def week_days(request, day):
    try:
      return HttpResponse(days_of_the_week.get(day))
    except:
      return HttpResponse("Day not found")
      
        
