from django.urls import path
from . import views

urlpatterns = [
    path("organizations/",views.OrganizationView.as_view()),
    path("practics/",views.PracticsView.as_view()),
    path("patient/",views.PatientView.as_view()),
    path("claim/",views.ClaimView.as_view()),
    path("payment/",views.PaymentView.as_view()),
]
