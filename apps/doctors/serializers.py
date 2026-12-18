from .models import Patient
from rest_framework import serializers


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = "__all__"
        ### The client can't set these. The server fill them .
        read_only_fields = ["id", "created_by", "created_at", "updated_at"]
