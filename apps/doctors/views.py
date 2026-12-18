from rest_framework import viewsets
from .serializers import PatientSerializer
from .models import Patient


# Create your views here.
class PatientViewSet(viewsets.ModelViewSet):
    """AUTO MATE CURD OPRATIONS """
    serializer_class= PatientSerializer

    def get_queryset(self):
        if getattr(self, "swagger_fake_view" , False):
            return Patient.objects.none()

        return Patient.objects.filter(created_by=self.request.user)

    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)