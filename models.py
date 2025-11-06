from django.contrib.gis.db import models

class Place(models.Model):
    name = models.CharField(max_length=100)
    location = models.PointField()  # Stores latitude-longitude

    def __str__(self):
        return self.name
