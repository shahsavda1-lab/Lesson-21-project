lower = int(input("Enter the lower range: "))
upper = int(input("Enter the upper range: "))
squares = []
even_squares = []
odd_squares = []
for num in range(lower, upper + 1):
    square = num ** 2
    squares.append(square)
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)
print("All square values:", squares)
print("Even square values:", even_squares)
print("Odd square values:", odd_squares)