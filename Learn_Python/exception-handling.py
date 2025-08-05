try:
    n1 = int(input("Entre a number "))
    n2 = int(input("Entre another number "))
    print(n1/n2)
except Exception as e:
    print("error in deviding ->",e)
finally:
    print("Finally to chalega hi")