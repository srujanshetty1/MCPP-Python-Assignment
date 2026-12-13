import mymath

print("1. Factorial")
print("2. Check Prime Number")
print("3. Reverse Number")

choice = int(input("Enter your choice: "))

if choice == 1:
    n = int(input("Enter a number: "))
    print("Factorial =", mymath.factorial(n))

elif choice == 2:
    n = int(input("Enter a number: "))

    if mymath.is_prime(n):
        print("It is a Prime Number")
    else:
        print("It is Not a Prime Number")

elif choice == 3:
    n = int(input("Enter a number: "))
    print("Reverse Number =", mymath.reverse_number(n))

else:
    print("Invalid Choice")
