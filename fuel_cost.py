distance = float(input("Enter travel distance (km): "))

fuel_consumption = 40   # km per liter
fuel_price = 13000      # Rp per liter

liters_needed = distance / fuel_consumption
total_cost = liters_needed * fuel_price

print("Fuel needed (liters):", liters_needed)
print("Total fuel cost:", total_cost)