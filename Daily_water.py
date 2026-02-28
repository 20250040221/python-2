people = int(input("Enter number of people: "))

water_per_person = 2.5
gallon_size = 19
price_per_gallon = 19000

weekly_water = people * water_per_person * 7

import math
gallons_needed = math.ceil(weekly_water / gallon_size)

total_cost = gallons_needed * price_per_gallon

print("Weekly water needed:", weekly_water, "liters")
print("Gallons needed:", gallons_needed)
print("Total budget:", total_cost)