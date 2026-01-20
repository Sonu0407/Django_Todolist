from django.urls import path
from . import views

app_name = 'todolist'

urlpatterns = [
    path("", views.index, name="index"),
    # /details/num
    path("<int:task_id>/", views.details, name="details"),
    # /addtask/
    path("add_task/", views.Get_form, name="add_task"),
    path("edit_task<int:task_id>/", views.edit, name="edit_task"),
    path("delete_task<int:task_id>/", views.delete_task, name="delete_task"),
    
]
