#Name: Diego Aguasvivas
#Assignment: Compound Interest
#Reflection: Share what you liked about this assignment?
#   I liked seeing how a real-world financial formula can be translated directly into clean Python code and seeing the exact balance calculated automatically.
#Share what you struggled with?
#   Getting the exact spacing and format specifiers with currency symbols and commas to match the required sample output perfectly.
#Why did you have to use () on the formula to calculate FV?
#   Parentheses were necessary to override standard operator precedence (PEMDAS/BODMAS), ensuring that division r/m is evaluated before adding 1, and the multiplication m*t is evaluated completely before being applied as the exponent.
#Share exactly 3 things you learned on this assignment:
#1. How to use float() and int() to properly cast user inputs for mathematical operations.
#2. How to apply formatting strings with commas for thousands and 2 decimal places (such as {:,.2f}).
#3. How operator precedence dictates order of operations and why parentheses are vital in compound exponent calculations.

# Prompt user for inputs matching the exact prompt strings
fPrincipalDMA = float(input("Enter the starting principal: "))
fAnnualRateDMA = float(input("Enter the annual interest rate: "))
iCompoundPerYearDMA = int(input("How many times per year is the interest compounded? "))
fYearsDMA = float(input("For how many years will the account earn interest? "))

# Calculate rate in decimal format
fRateDecimalDMA = fAnnualRateDMA / 100.0

# Calculate Future Value using FV = PV * (1 + r/m)**(m*t)
fFutureValueDMA = fPrincipalDMA * ((1.0 + (fRateDecimalDMA / iCompoundPerYearDMA)) ** (iCompoundPerYearDMA * fYearsDMA))

# Display the formatted result matching sample output exactly:
# Sample: "At the end of 2 years you will have $ 1,051.22"
# If years is entered as a whole number, format without decimals in display
if fYearsDMA.is_integer():
    sYearsFormattedDMA = str(int(fYearsDMA))
else:
    sYearsFormattedDMA = str(fYearsDMA)

print(f"At the end of {sYearsFormattedDMA} years you will have $ {fFutureValueDMA:,.2f}")
