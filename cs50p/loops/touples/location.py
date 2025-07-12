import sys
## touples are better only if you will never need to change the value

def main():
    coordinate_tuple = (42.376, -71.115)
    coordinate_list = [42.376, -71.115]
    print(F"{sys.getsizeof(coordinate_tuple)} bytes")
    print(F"{sys.getsizeof(coordinate_list)} bytes")



##    coordinates = (42.376, -71.115)
##    latitude, longitude = coordinates
##    print(f"Latitude: {latitude}")
##    print(f"Longitutde: {longitude}")
##    print(f"Latitude: {coordinates[0]}")
##    print(f"Longitutde: {coordinates[1]}")

main()
