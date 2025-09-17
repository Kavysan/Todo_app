from django.urls import path
from . import views

app_name = "tables"

urlpatterns = [
    path('',views.todo_table, name='todo_table'),
    path('add-task/', views.add_task, name="add_task"),
    path('update_status/<int:pk>/', views.update_status, name='update_status'),
    path('delete_task/<int:pk>/', views.delete_task, name='delete_task')
]
