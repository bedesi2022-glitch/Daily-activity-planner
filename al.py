temperature = int(input("Enter todays temperature in celcius:  "))
if temperature < 20:
    outfit = "jacket"
    print("It is cold today , wear warm clothes today.")
    print("Wear a" , outfit )
else:
    outfit = "T-shirt"
    print("It is warm today , you can play outside but drink water.")
    print("Wear a" , outfit )
is_raining = input("It is raining today? (yes/no): ")
if is_raining == "Yes":
    print("Bring an umbrella! dont go to play out")
Wind_speed = int(input("Enter the wind speed in km/h:  "))
if Wind_speed  >  30:
    needs_windbreaker = "Yes"
    print("It is windy today take care of yourself , play near our house only it may rain.")
    print("Wear a windbreaker over your" , outfit)
else:
    needs_windbreaker = "no"
    print("It is calm today , study or play or go out.")
    print("No windbreaker needed over your" , outfit)
has_puddles = input("Are thes puddles on the ground? (yes/no): ")
if has_puddles == "Yes":
    shoes = "boots"
    print("The ground is wet , you may slip.")
    print("Wear" , shoes)
else:
    shoes = "sneakers"
    print("The ground is dry drink water today.")
    print("Wear" , shoes)
print("")
print("Wheather check complete!")
print("===== WHEATHER OUTFIT PICKER AND DAILY ACTIVITY PLANNER =====")
print("Temperature:" , temperature)
print("Outfit chosen:" , outfit)
print("Raining:" , is_raining)
print("Windbreaker needed:", needs_windbreaker)
print("Shoes chosen:", shoes)
print("========================================")




    

