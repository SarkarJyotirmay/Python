nums = []

for _ in range(10):
    nums.append(int(input("Entre a number ")))

ans = 0

for num in nums:
    if num%2 == 0:
        ans += num

print("Ans is", ans, sep="-> ")




