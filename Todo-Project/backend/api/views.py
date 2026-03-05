from django.contrib.auth import get_user_model
from api.models import Todo

from .serializers import (
    MyTokenObtainPairSerializer,
    RegisterSerializer,
    TodoSerializer
)

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated

User = get_user_model()


# =====================================
# LOGIN VIEW (JWT)
# =====================================
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer


# =====================================
# REGISTER VIEW
# =====================================
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# =====================================
# GET ALL ROUTES (TESTING)
# =====================================
@api_view(['GET'])
def getRoutes(request):

    routes = [
        '/api/token/',
        '/api/register/',
        '/api/token/refresh/',
        '/api/todo/',
        '/api/todo/<id>/',
        '/api/test/',
    ]

    return Response(routes)


# =====================================
# TEST ENDPOINT (JWT PROTECTED)
# =====================================
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def testEndPoint(request):

    if request.method == 'GET':

        return Response({
            'message': f'Hello {request.user.username}, API is working!',
            'user': request.user.email
        }, status=status.HTTP_200_OK)

    elif request.method == 'POST':

        return Response({
            'message': 'POST request successful!'
        }, status=status.HTTP_200_OK)


# =====================================
# LIST TODOS + CREATE TODO
# =====================================
class TodoListView(generics.ListCreateAPIView):

    serializer_class = TodoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Todo.objects.filter(
            user=self.request.user
        ).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# =====================================
# RETRIEVE + UPDATE + DELETE TODO
# =====================================
class TodoDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = TodoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Todo.objects.filter(
            user=self.request.user
        ).order_by('-created_at')