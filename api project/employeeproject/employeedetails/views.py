from rest_framework import viewsets
from .models import employee
from .serializers import employeeSerializer
class employeeViewSet(viewsets.ModelViewSet):
    queryset = employee.objects.all()
    serializer_class = employeeSerializer
