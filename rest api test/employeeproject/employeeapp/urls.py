from django.urls import path,include
from rest_framework.routers import DefaultRouter
from.views import EmployeeViewSets
router = DefaultRouter()
router.register('employees',EmployeeViewSets)
urlpatterns = [
    path('', include(router.urls))
]