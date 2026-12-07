from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_info_view, name='student_form'),
]