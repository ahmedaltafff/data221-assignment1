import math
def circleAreaCoverage(radiusOfCircle1, radiusOfCircle2):

    if radiusOfCircle1 <= 0 or radiusOfCircle2<= 0:
        return "Radii must be positive numbers"
    if radiusOfCircle1 != int(radiusOfCircle1) or radiusOfCircle2 != int(radiusOfCircle2):
        return "radii must be integers"

    area_of_circle1 = math.pi * radiusOfCircle1**2
    area_of_circle2 = math.pi * radiusOfCircle2**2

    if area_of_circle1 < area_of_circle2:
        percentage = (area_of_circle1/area_of_circle2)* 100
    else:
        percentage = (area_of_circle2/area_of_circle1)* 100
    return percentage
print(circleAreaCoverage(3,4))

