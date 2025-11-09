from django.urls import path
from . import views
from .views import EmployeeListCreateAPIView

urlpatterns = [
    path('employee/', views.EmployeeListCreateAPIView.as_view(), name='employee-create'),
    path('students/', views.StudentListCreateAPIView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', views.StudentRetrieveUpdateDestroyAPIView.as_view(), name='student-detail'),
]