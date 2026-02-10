def hotel(nights):
    return nights * 140

def plane(city):
    if city == "Paris":
        return 200
    elif city == "New York":
        return 250
    elif city == "Tokyo":
        return 300
    elif city == "Agra":
        return 150
    
def car(days):
    if days>=7:
        return days*40-50
    elif days>=3:
        return days*40-20
    else:
        return days*40
    
def trip(city, days, spending_money):
    return hotel(days-1)+plane(city)+car(days)+spending_money


print("Cost of Car Rental: ", car(int(input("Enter number of days for car rental: "))))

print("Cost of Plane RIde: ", plane(input("Enter city for plane ride (Paris/ New York/ Tokyo/ Agra): ")))

print("Cost of Hotel: ", hotel(int(input("Enter number of nights for hotel stay: "))))

print("Total Cost: ", trip(input("Enter city for plane ride (Paris/ New York/ Tokyo/ Agra): "), int(input("Enter number of days for car rental: ")), int(input("Enter spending money: "))))

