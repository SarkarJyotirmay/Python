# take input list of ages print their age category

ages = []
for _ in range(10):
    age = int(input("Enter age "))
    ages.append(age)

def categorize(ages):
    for age in ages:
        if age < 10:
            print(age, "child", sep="->")
        elif age < 21:
            print(age, "teen", sep="->")
        else:
            print(age, "adult", sep="->")


categorize(ages)