from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import employeeViewSet
router = DefaultRouter()
router.register('employee', employeeViewSet)
urlpatterns = [
    path('', include(router.urls))
]