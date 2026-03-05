from django.urls import path
from .views import (
    MyTokenObtainPairView,
    RegisterView,
    TodoListView,
    TodoDetailView,
)

from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [

    path('token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('register/', RegisterView.as_view(), name='register'),

    path('todo/', TodoListView.as_view(), name='todo_list'),
    path('todo/<int:pk>/', TodoDetailView.as_view(), name='todo_detail'),

]