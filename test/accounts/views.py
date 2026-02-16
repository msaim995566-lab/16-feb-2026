from rest_framework import generics , permissions
from rest_framework.authtoken.views import ObtainAuthToken
from .serializers import RegisterSerializer 
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.views import APIView

# Create your views here.

class SignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class LoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        token = response.data["token"]
        return Response({"token":token})

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request):
        request.user.auth_token.delete()
        return Response ({"detail":"loggod out"})

