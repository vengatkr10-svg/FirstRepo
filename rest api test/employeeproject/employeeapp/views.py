
from rest_framework import viewsets
from .models import Employee
from .serializers import EmployeeSerializers

class EmployeeViewSets(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers

# Create your views here.
