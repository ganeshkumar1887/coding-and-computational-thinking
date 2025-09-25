a, b, c = int(input("Enter three numbers: "))
largest = a if a > b and a > c else b if b > c else c
print(f"Largest: {largest}")