from rest_framework import viewsets
from .models import Doctor
from .serializers import DoctorSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsCreatorOrReadOnly

class DoctorViewSet(viewsets.ModelViewSet):

    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated, IsCreatorOrReadOnly ]

    def perform_create(self, serializer):
        return serializer.save(created_by=self.request.user)