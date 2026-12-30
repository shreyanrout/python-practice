elec_used = float(input("Enter the number of units of electricity consumed: "))
bill = 0

if elec_used <= 100:
  bill = elec_used * 2
elif elec_used <= 200:
  bill = (100 * 2) + ((elec_used - 100) * 3.5)
elif elec_used <= 300:
  bill = (100 * 2) + (100 * 3.5) + ((elec_used - 200) * 5)
else:
  bill = (100 * 2) + (100 * 3.5) + (100 * 5) + ((elec_used - 300) * 7)

print(f"The electricity bill is {bill}")
