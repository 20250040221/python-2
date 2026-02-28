total_bill = float(input("Enter total bill (Rp): "))
people = int(input("Enter number of people: "))

tax = 0.10
total_after_tax = total_bill + (total_bill * tax)
each_person = total_after_tax / people

print("Total after tax:", total_after_tax)
print("Each person pays:", each_person)