from rest_framework import serializers
from .models import Organization , Practice , Procedure , Patient , Claim 
class OrganizationSerializers(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ("id","name")

class ProcedureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Procedure
        fields = ("id","name")

class PracticsSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source="organization.name",read_only=True)
    procedures = ProcedureSerializer(many=True,read_only=True)
    class Meta:
        model = Practice
        fields = ("id","name","address","organization_name","phone_number","email","procedures")


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ("id","name")

class ClaimSerialzer(serializers.ModelSerializer):
    practics = serializers.PrimaryKeyRelatedField(
        queryset=Practice.objects.all()
    )
    procedure = serializers.PrimaryKeyRelatedField(
        queryset = Procedure.objects.all()
    )
    class Meta:
        model = Claim
        fields = ("id","practics","procedure","status","total","paymnet")

