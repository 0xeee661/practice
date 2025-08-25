from django.urls import path
from . import views

urlpatterns = [
  path("", views.index),
  path("<int:day>", views.week_days_with_number),
  path("<str:day>", views.week_days, name="week_days")
]
