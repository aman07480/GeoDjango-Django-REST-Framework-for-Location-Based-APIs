from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Place

class NearbyPlaces(APIView):
    def get(self, request):
        user_lat = float(request.GET.get("lat"))
        user_lon = float(request.GET.get("lon"))
        radius = int(request.GET.get("radius", 5000))  # meters default 5km

        user_location = Point(user_lon, user_lat, srid=4326)

        places = Place.objects.annotate(
            distance=Distance("location", user_location)
        ).filter(distance__lte=radius).order_by("distance")

        data = [
            {
                "name": p.name,
                "distance_in_km": round(p.distance.km, 2)
            }
            for p in places
        ]

        return Response({"nearby_places": data})
