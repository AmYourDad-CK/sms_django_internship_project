from django.urls import path
from django.http import HttpResponse

app_name = "students"

urlpatterns = [
    path(
        "",
        lambda request: HttpResponse("<h1>Students Page</h1>"),
        name="student_list"
    ),
]