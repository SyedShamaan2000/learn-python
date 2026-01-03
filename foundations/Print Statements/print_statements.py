# Types of Print Statements in Python
# This script demonstrates different ways to use print statements in Python.
# Basic print statement
print("Hello, World!")
# Print multiple items
print("Hello,", "World!", 2024)
# Print with custom separator
print("Hello", "World", sep="-")
# Print without a newline at the end
print("Hello, World!", end=" ")
print("This is on the same line.")
# Print formatted string using f-strings
name = "Alice"
age = 30
print(f"{name} is {age} years old.")
# Print formatted string using format() method
print("{} is {} years old.".format(name, age))
# Print using old-style formatting
print("%s is %d years old." % (name, age))
# Print multi-line string
print("""This is a multi-line
print statement.""")
# Print with escape characters
print("Hello,\nWorld!\tThis is indented.")
# Print to a file
with open("output.txt", "w") as f:
    print("This will be written to a file.", file=f)
# Print with flush
import time
print("Loading...", end="", flush=True)
time.sleep(2)
print("\rDone!        ")