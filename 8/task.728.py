from math import acos, cos, radians, sin

def read_number():
    while True:
        try:
            return float(input())
        except ValueError:
            print("Enter a number.")


lat1 = radians(read_number())
lon1 = radians(read_number())
lat2 = radians(read_number())
lon2 = radians(read_number())

angle = sin(lat1) * sin(lat2) + cos(lat1) * cos(lat2) * cos(lon1 - lon2)
distance = 6371.032 * acos(max(-1, min(1, angle)))
print(f"The distance is {distance:.2f} km.")


