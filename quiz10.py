#list of available cars
available_cars={"jeep","suv","sedan"}
#user to input car name
car_name=input("Enter the car name:").lower()
#check if available
if car_name in available_cars:
    print(f"The car {car_name} we have that car type")
else:
    print(f"The car {car_name} sorry,not available")