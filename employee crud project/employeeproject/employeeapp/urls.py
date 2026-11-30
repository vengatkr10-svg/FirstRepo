from django.urls import path
from.import views
urlpattern = [
    path('add/', views.add_employee, name='add_employee'),
]