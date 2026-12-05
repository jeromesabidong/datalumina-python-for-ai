class Location:
    def __init__(self, latitude, longitude):
        self.latitude = latitude
        self.longitude = longitude

    def tuplize(self):
        return (self.latitude, self.longitude)

# my location weather
lat = 37.54622
lon = 126.8468
my_location = Location(lat, lon)

print(my_location.tuplize())