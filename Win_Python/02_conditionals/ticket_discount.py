# take input of age and day if age <= 12 ticket price is 8$ above 8 yrs ticket prince is 12$ if wednesday everyoe gets a 2$ discount

age = int(input("Enter age"))
day = input("Enter day")

price = 12

if age <= 12:
    price = 8

if day.lower().replace(" ", "") == "wednesday":
    price -= 2

print("Ticket price is",price, "$")
