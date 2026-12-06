from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.student_list, name='student_list'),
    path('create/', views.student_create, name='student_create'),
    path('update/<int:pk>/', views.student_update, name='student_update'),
    path('delete/<int:pk>/', views.student_delete, name='student_delete'),

    # TEACHER URLS
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teacher/add/', views.teacher_add, name='teacher_add'),
    path('teacher/edit/<int:id>/', views.teacher_edit, name='teacher_edit'),
    path('teacher/delete/<int:id>/', views.teacher_delete, name='teacher_delete'),

    path('dashboard/', views.dashboard, name='dashboard'),
]
