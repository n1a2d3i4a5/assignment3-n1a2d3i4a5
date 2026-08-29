
# ==========================================
# Problem 3: Count Even Numbers
# ==========================================
def problem3():
    """
    Ask the user to enter a positive integer.
    Count how"""

"""
n = int(input("Enter a positive integer: "))
    count = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            count += 1
    print(f"Number of even numbers between 1 and {n}: {count}")

# ==========================================
# Problem 1: Sum of Numbers
# ==========================================
def problem1():
 """   
"""Ask the user to enter a positive integer.
Print the sum of all numbers from 1 to n."""

    
n = int(input("Enter a positive integer: "))
total_sum = 0
for i in range(1, n + 1):
        total_sum += i
print(f"The sum from 1 to {n} is: {total_sum")

    


# ==========================================
# Problem 2: Multiplication Table
# ==========================================
def problem2():
    """
    Ask the user to enter a number.
    Print its multiplication table from 1 to 10.
    """
num = int(input("Enter a number: "))
for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
    


# ==========================================
# Problem 4: Guess the Secret Number
# ==========================================
def problem4():
    """
    The secret number is 15.

    Keep asking the user to guess the number
    until they enter the correct value.
    """

    # Write your code here
    secret_number = 15
    while True:
        guess = int(input("Guess the secret number: "))
        if guess == secret_number:
            print("Correct! You guessed the secret number.")
            break
        else:
            print("Wrong guess, try again!")


# ==========================================
# Problem 5: Draw a Square of Stars
# ==========================================
def problem5():
    """
    Ask the user to enter the size of a square.

    Print a square made of '*' characters.
    """

    # Write your code here
    
size = int(input("Enter the size of the square: "))
for _ in range(size):
        print("*" * size)

# ==========================================
# Main Menu
# ==========================================
if __name__ == "__main__":
    print("Python Loops Practice")
    print("1. Sum of Numbers")
    print("2. Multiplication Table")
    print("3. Count Even Numbers")
    print("4. Guess the Secret Number")
    print("5. Draw a Square of Stars")

    choice = input("\nChoose a problem to run (1-5): ")

    if choice == "1":
        problem1()
    elif choice == "2":
        problem2()
    elif choice == "3":
        problem3()
    elif choice == "4":
        problem4()
    elif choice == "5":
        problem5()
    else:
        print("Invalid choice.")