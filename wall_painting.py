# Wall Painting Area

length = float(input("Enter room length (m): "))
width = float(input("Enter room width (m): "))
height = float(input("Enter room height (m): "))

# wall area (exclude floor & ceiling)
wall_area = 2 * (length * height) + 2 * (width * height)

paint_coverage = 10  # m² per can
paint_cans = wall_area / paint_coverage

import math
paint_cans = math.ceil(paint_cans)

print("Total wall area:", wall_area)
print("Paint cans needed:", paint_cans)