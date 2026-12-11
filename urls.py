"""URL configuration for GestionCabinetMedical project."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('AccountApp.urls')),
    path('rdv/', include('AppointmentApp.urls')),
]

# Permet d'ouvrir les ordonnances ({{ rdv.prescription.url }}) en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
