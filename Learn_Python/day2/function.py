# def sum (n1=10, n2=10) :
#     return n1 + n2

# sum1 = sum(3,7)
# print(sum1)
# sum2 = sum()
# print(sum2)

# def addAll (*nums) :
#     ans = 0
#     for i in nums:
#         ans += i
#     return ans

# print(addAll(1,2,3,4,5))

# def studentsInfo (**kwargs) :
#     for key,val in kwargs.items() :
#         print(key, "->", val)
    

# studentsInfo(name="Urvi", age=20, is_passed=True)

# find factorial

def fact (n) :
    if n == 0 :
        return 1
    ans = 1
    for i in range(1,n+1):
        ans *= i
    return ans

print(fact(4))

