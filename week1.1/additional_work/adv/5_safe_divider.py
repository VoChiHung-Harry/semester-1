"""Advanced Task 5: Safe Divider
- Ask for a numerator and a denominator.
- Convert both inputs to integers and divide them to get a result.
- Use try/except to catch both non-numeric input and division by zero, giving useful messages for each case.
- Only print the final answer when the calculation succeeds.
"""

# TODO: wrap the risky operations in a try/except block
try:
    numerator_input = input("Enter the numerator: ")
    denominator_input = input("Enter the denominator: ")
# TODO: convert the values to integers and perform the division
    numerator = int(numerator_input)
    denominator = int(denominator_input)
    result = numerator / denominator
except ValueError:    
# TODO: print clear feedback when something goes wrong
    print("Error occur! Please enter whole number only.")
except ZeroDivisionError:
    print("Error occur! You cannot divide by 0.")
# TODO: only show the answer when the division succeeds
else:
    print(f"{numerator} / {denominator} = {result}")