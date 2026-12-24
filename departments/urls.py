from django.urls import path
from django.http import HttpResponse

app_name = "departments"

urlpatterns = [
    path(
        "",
        lambda request: HttpResponse("<h1>Departments Page</h1>"),
        name="department_list"
    ),
]