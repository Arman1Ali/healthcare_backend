from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.patients.models import Patient

from .models import PatientDoctorMapping
from .serializers import MappingSerializer


class MappingListCreateView(generics.ListCreateAPIView):
    """GET /api/mappings/  -> list.   POST /api/mappings/ -> assign a doctor."""
    serializer_class = MappingSerializer

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return PatientDoctorMapping.objects.none()
        # Only mappings of this user's own patients.
        # select_related fetches patient and doctor in the same query (faster).
        return PatientDoctorMapping.objects.filter(
            patient__created_by=self.request.user
        ).select_related("patient", "doctor")


class MappingDetailView(APIView):
    """
    The assignment gives two different meanings to the same URL shape:
      GET    /api/mappings/<patient_id>/ -> doctors assigned to that patient
      DELETE /api/mappings/<id>/         -> remove one mapping
    So <pk> means patient id for GET and mapping id for DELETE.
    """

    @extend_schema(responses=MappingSerializer(many=True))
    def get(self, request, pk):
        # 404 if the patient doesn't exist or belongs to another user
        patient = get_object_or_404(Patient, pk=pk, created_by=request.user)
        mappings = PatientDoctorMapping.objects.filter(
            patient=patient
        ).select_related("patient", "doctor")
        return Response(MappingSerializer(mappings, many=True).data)

    @extend_schema(responses={204: None})
    def delete(self, request, pk):
        mapping = get_object_or_404(
            PatientDoctorMapping, pk=pk, patient__created_by=request.user
        )
        mapping.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)   # success, no body


