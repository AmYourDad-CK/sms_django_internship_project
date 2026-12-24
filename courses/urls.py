from django.urls import path
from django.http import HttpResponse

app_name = "courses"

urlpatterns = [
    path(
        "",
        lambda request: HttpResponse("<h1>Courses Page</h1>"),
        name="course_list"
    ),
]