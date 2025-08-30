from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),   # Home page
    path("list/", views.employee_list, name="employee_list"),  # View employees
    path("add/", views.add_employee, name="add_employee"),     # Add employee
    path("edit/<int:employee_id>/", views.edit_employee, name="edit_employee"),  # Edit
    path("delete/<int:employee_id>/", views.delete_employee, name="delete_employee"),  # Delete
]