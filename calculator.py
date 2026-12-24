import time
def time_lines(seconds):
    time.sleep(seconds)

print("This is a simple calculator.")
time_lines(1.45)
print("1 — Addition (+)")
time_lines(0.75)
print("2 — Subtraction (-)")
time_lines(0.75)
print("3 — Division (/)")
time_lines(0.75)
print("4 — Multiplication (*)")
time_lines(0.75)
print("----------")
result = 0
while True:
    operation = int(input("Pick an operation (from 1 to 4): "))
    first_number = float(input("Enter your first number: "))
    second_number = float(input("Enter your second number: "))
    if operation == 1:
        result = first_number + second_number
    elif operation == 2:
        result = first_number - second_number
    elif operation == 3:
        if second_number == 0:
            print("Division by zero is impossible.")
            continue
        result = first_number / second_number
    elif operation == 4:
        result = first_number * second_number
    time_lines(0.5)
    print("---------")
    print(f"Your result is {result:g}.")
    print("---------")
    exit = input("Would you like to exit? (yes or no) ").lower()
    if exit == "yes":
        print("Come again soon!")
        break
    else:
        print("-----")
