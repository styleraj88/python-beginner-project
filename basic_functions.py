# -----------------------------
# 1. Largest of 3 numbers
# -----------------------------
def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

a = 10
b = 25
c = 15

print("Largest number is:", largest_of_three(a, b, c))


# -----------------------------
# 2. String length without len()
# -----------------------------
def string_length(s):
    count = 0
    for char in s:
        count += 1
    return count

text = "Hello"
print("String length is:", string_length(text))