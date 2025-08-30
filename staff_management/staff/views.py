from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from django.contrib import messages

def home(request):
    return render(request, "home.html")

def employee_list(request):
    # Start with all employees
    employees = Employee.objects.all()

    # Get the filter criteria from the URL (e.g., /?name=John)
    name_query = request.GET.get('name')
    department_query = request.GET.get('department')

    # If a name is provided, filter the queryset
    if name_query:
        employees = employees.filter(name__icontains=name_query)

    # If a department is provided, filter the queryset further
    if department_query:
        employees = employees.filter(department__icontains=department_query)

    return render(request, "employee_list.html", {"employees": employees})

def add_employee(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        department = request.POST.get('department')
        role = request.POST.get('role')
        join_date = request.POST.get('join_date')

        if Employee.objects.filter(email=email).exists():
            messages.error(request, 'An employee with this email already exists.')
            return render(request, "add_employee.html")

        Employee.objects.create(
            name=name,
            email=email,
            department=department,
            role=role,
            join_date=join_date
        )
        return redirect("employee_list")
        
    return render(request, "add_employee.html")

def edit_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    if request.method == "POST":
        employee.name = request.POST.get('name')
        employee.email = request.POST.get('email')
        employee.department = request.POST.get('department')
        employee.role = request.POST.get('role')
        employee.join_date = request.POST.get('join_date')
        employee.save()
        return redirect("employee_list")

    return render(request, "edit_employee.html", {"employee": employee})

def delete_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    employee.delete()
    return redirect("employee_list")