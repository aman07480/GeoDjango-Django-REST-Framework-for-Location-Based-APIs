from django.urls import path
from .views import PlaceListCreateView, NearbyPlaces

urlpatterns = [
    path("places/", PlaceListCreateView.as_view()),
    path("places/nearby/", NearbyPlaces.as_view()),
]
