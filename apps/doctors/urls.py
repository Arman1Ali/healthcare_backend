from rest_framework.routers import SimpleRouter
from .views import PatientViewSet

router = SimpleRouter()
router.register("", viewset= PatientViewSet, basename="patient")

urlpatterns = router.urls