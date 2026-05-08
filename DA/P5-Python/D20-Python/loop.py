for x in range(10):
    print(x,end=",")

print("\nEVEN")
for x in range(10):
    if x % 2 == 0:
        print(x)

# Task: DO the sum of all 0 to 10
# Task: Do the sum of all 10 to 50
# Task: Do the sum of all EVEN numbers from 10 to 100
# Task: Print Table of 5 using for and range()


# Task: Do the sum of all 10 to 50
sum = 0
for x in range(10,51):
    sum = sum + x

print(f"Total is { sum }")


# Task: Print Table of 5 using for and range()

x = 5
while x < 51:
    print(x,end=' ')
    x = x + 5









