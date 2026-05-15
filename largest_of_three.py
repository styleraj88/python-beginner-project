def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# input values
a = 10
b = 25
c = 15

# function call + output
print("Largest number is:", largest_of_three(a, b, c))