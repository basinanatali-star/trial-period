def circle_area(r: float) -> int:
    pi = 3.14
    circle_square = pi * r**2
    return circle_square


def format_description(r, area):
    return "Radius is " + str(r) + "; area is " + str(round(area, 2))


def get_info(r: float):
    area = circle_area(r)
    description = format_description(r, area)
    print(description)


radius = int(input("Enter circle radius (int): "))
get_info(radius)
