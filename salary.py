base_salary = 5000000
allowance = 750000

gross_salary = base_salary + allowance

bpjs = 0.02 * gross_salary
tax = 0.05 * gross_salary

net_salary = gross_salary - (bpjs + tax)

print("Net salary received:", net_salary)