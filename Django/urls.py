from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_student, name='add_student'),
    path('add-model/', views.add_student_model, name='add_student_model'),
    path('', views.student_list, name='student_list'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/edit/<int:id>/', views.edit_course, name='edit_course'),
    path('courses/delete/<int:id>/', views.delete_course, name='delete_course'),
]