def ft_water_reminder():
    days_input = int(input("Days since last watering: "))
    if(days_input > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")