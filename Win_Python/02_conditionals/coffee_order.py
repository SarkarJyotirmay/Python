coffee = input("Enter your order ")
is_extra_expresso_needed = int(input("Enter 1 for yes 0 for no "))

if(len(coffee.strip()) > 2):
    if(is_extra_expresso_needed):
        print(coffee, "with exrtra expresso")
    else:
        print(coffee, "without extra expresso")
