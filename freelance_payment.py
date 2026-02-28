hours = float(input("Enter working hours: "))
minutes = float(input("Enter working minutes: "))
rate = float(input("Enter pay rate per hour (Rp): "))

total_hours = hours + (minutes / 60)
payment = total_hours * rate

print("Total payment:", payment)