age = 21
height = 160.5
name = "Abhi"
is_student = True

# Step 2: Print types
print(type(age))
print(type(height))
print(type(name))
print(type(is_student))

# Step 3: Arithmetic operations
a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# Step 4: Type conversion
user_age = input("Enter your age: ")
try:
    age_int = int(user_age)
    print(f"After 5 years, your age will be {age_int + 5}")
except ValueError:
    print("Invalid input!")

# Step 5: String concatenation
print("My name is " + name)
print(f"My height is {height}")

# Step 6: Dynamic typing
x = 100
print(x, type(x))
x = "Hundred"
print(x, type(x))
x = 100.5
print(x, type(x))