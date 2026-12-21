# Name: Diego Aguasvivas
# Assignment: Temp Converter
# Reflection: Share what you liked about this assignment?
# I liked applying conditional logic to real-world formulas and seeing how user inputs change program execution flow.
#
# Share what you struggled with?
# I had to pay close attention to properly validating both uppercase and lowercase inputs while keeping the nested conditions clean without using advanced features like functions or loops.
#
# Explain how the if/else and if/elif/else works and how they differ. Which one did you code for this assignment?
# An if/else structure provides two alternative paths: if the condition is true, the if block executes; otherwise, the else block runs. An if/elif/else structure allows evaluating multiple sequential conditions one by one until one is met. For this assignment, I used if/elif/else to evaluate whether the user entered Fahrenheit ('F'/'f'), Celsius ('C'/'c'), or an invalid scale, and nested if/else statements inside each branch to validate temperature thresholds before calculating.
#
# Share 3 things you learned on this assignment:
# 1. How to use Hungarian notation with variable prefixes and personal initial suffixes.
# 2. How to format floating-point numbers to exactly one decimal place in print statements.
# 3. How to control program flow and error messaging using standard conditional branches without looping.

# 1. Welcome message containing the student's name
print("Welcome to Diego Aguasvivas's Temperature Converter")

# 4. Prompt user for temperature (real numbers allowed) using Hungarian notation with initials DMA
fTempEnteredDMA = float(input("Enter a temperature: "))

# 5. Prompt user for scale (F/f or C/c)
sScaleEnteredDMA = input("Is the temp F for Fahrenheit or C for Celsius? ")

# 6, 7, 8. Conditional logic using if/elif/else structure
if sScaleEnteredDMA == 'F' or sScaleEnteredDMA == 'f':
    # Validate Fahrenheit limit (> 212)
    if fTempEnteredDMA > 212:
        print("Temp can not be > 212")
    else:
        # Celsius = (5.0 / 9) * (USER ENTERED TEMP - 32)
        fCelsiusResultDMA = (5.0 / 9.0) * (fTempEnteredDMA - 32.0)
        print(f"The Celsius equivalent is: {fCelsiusResultDMA:.1f}")

elif sScaleEnteredDMA == 'C' or sScaleEnteredDMA == 'c':
    # Validate Celsius limit (> 100)
    if fTempEnteredDMA > 100:
        print("Temp can not be > 100")
    else:
        # Fahrenheit = ((9.0 / 5.0) * USER ENTERED TEMP) + 32
        fFahrenheitResultDMA = ((9.0 / 5.0) * fTempEnteredDMA) + 32.0
        print(f"The Fahrenheit equivalent is: {fFahrenheitResultDMA:.1f}")

else:
    # Invalid scale entered
    print("You must enter a F or C")
