from django.urls import path
from . import views

urlpatterns = [
    path('', views.question_of_the_day, name='question_of_the_day'),
    path('list/', views.questions_list, name='questions_list'),
    path('add/', views.add_question, name='add_question'),
    path('edit/<int:q_id>/', views.edit_question, name='edit_question'),
    path('delete/<int:q_id>/', views.delete_question, name='delete_question'),
    path('register/', views.register, name='register'),
]