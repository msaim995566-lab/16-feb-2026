from rest_framework import generics , permissions , filters
from .serializers import OrganizationSerializers , PracticsSerializer , PatientSerializer , ClaimSerialzer 
from .models import Organization , Practice , Patient , Claim 
from django.db.models import Sum
from rest_framework.views import APIView
from datetime import date
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

# Create your views here.


class OrganizationView(generics.ListAPIView):
    permission_classes = [permissions.IsAdminUser]
    serializer_class = OrganizationSerializers
    queryset = Organization.objects.all()

class PracticsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = PracticsSerializer
    filter_backends = [filters.SearchFilter,DjangoFilterBackend]
    filterset_fields = ["organization__name",]
    search_fields = ["name"]
    queryset = Practice.objects.all()

class PatientView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = PatientSerializer

    def get_object(self):
        return self.request.user.patient
    
class ClaimView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ClaimSerialzer

    def get_queryset(self):
        return Claim.objects.filter(user=self.request.user)  

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)  

class PaymentView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ClaimSerialzer
    
    def get_queryset(self):
        return Claim.objects.filter(user=self.request.user,status="paid")

    