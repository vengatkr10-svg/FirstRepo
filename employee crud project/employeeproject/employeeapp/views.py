from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee
# CREATE
def add_employee(request):
    if  request.method == 'POST':
        name=request.POST.get("name")
        age=request.POST.get("age")
        salary=request.POST.get("salary")
        department=request.POST.get("department")
        Employee.objects.create(
            name=name,
            age=age,
            salary=salary,
            department=department
        )
        return redirect('employee.html')
    return render(request,'employeeapp/employee_form.html')
# READ


# Create your views here.
