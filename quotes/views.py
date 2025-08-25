from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, Http404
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
  days_html_list = []
  for day in days:
    days_html_list.append({"id": day.lower(), "name": day})

  return render(request, "quotes/quotes.html", {
    "quotes": days_html_list
  })


def week_days_with_number(request, day):
    days = list(days_of_the_week.keys())
    if(day > len(days)):
      raise Http404()

    redirect_day = days[day - 1]
    redirect_path = reverse("week_days", args=[redirect_day])
    return HttpResponseRedirect(redirect_path)

def week_days(request, day):
    try:
      return HttpResponse(days_of_the_week.get(day))
    except:
      raise Http404()
      
        
