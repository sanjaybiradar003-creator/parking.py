vehicle = input("Enter vehicle type: ")
vehicle = input("enter vehicle number:")
hours = int(input("Enter parking hours: "))
if vehicle.lower() == "two-wheeler":
 fee = hours * 20
elif vehicle.lower() == "four-wheeler":
 fee = hours * 50
elif vehicle.lower() == "heavy vehicle":
 fee = hours * 100
else:
 fee = 0
 print("Invalid vehicle type")
print("Vehicle:", vehicle)
print("Parking hours:", hours)
