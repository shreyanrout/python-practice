initial = 50
saving_perday = 10
day=0
first_day200 = None
final = initial + saving_perday * 29

for day in range (1,31,1):
    print(f"Day {day}: {initial + saving_perday * day }")
    
    
print(f"Amount saved at the end of 30 days = {initial + saving_perday * 29}")

for day in range (1,31,1):
    if initial + saving_perday * day >= 200:
        print(f"First day with savings more or equal to 200 is: {day}")
        break

print(f"Average is : {(initial + final)/2}")