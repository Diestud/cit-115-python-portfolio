#Name: Diego Aguasvivas
#Assignment: Grade Analyzer
#Reflection: Share what did you liked about this assignment?
# I liked learning how to build complex conditional logic to drop the lowest grade without relying on built-in functions like min() or lists.
#
#Share what you struggled with?
# I struggled with structuring the nested if/elif/else statements efficiently to ensure the average calculation only happens once for both scenarios.
#
#Share how you figured out to the drop the lowest grade and how many if statements
# I figured out how to drop the lowest grade by comparing all four test scores against each other using a series of efficient if/elif statements to isolate which test score was the lowest, and then using boolean flags to subtract it before dividing by 3.
#
#Share 3 things you learned on this assignment:
# 1. How to validate user inputs to reject negative numbers and invalid dropdown selections using exit().
# 2. How to apply Hungarian notation with custom variable suffixes like DMA.
# 3. How to format floating-point numeric output to a specific decimal place.

# Prompt for the person's name
strNameDMA = input("Name of person that we are calculating the grades for: ")

# Prompt for the 4 test scores (whole numbers)
iTest1DMA = int(input("Test 1: "))
iTest2DMA = int(input("Test 2: "))
iTest3DMA = int(input("Test 3: "))
iTest4DMA = int(input("Test 4: "))

# Validation: Check if any test score is less than 0
if iTest1DMA < 0 or iTest2DMA < 0 or iTest3DMA < 0 or iTest4DMA < 0:
    print("Test scores must be greater than 0")
    exit()

# Prompt asking if the lowest grade should be dropped (Y or N)
strDropDMA = input("Do you wish to Drop the Lowest Grade Y or N? ")

# Validation: Check if input is strictly Y or N
if strDropDMA != "Y" and strDropDMA != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    print("Enter Y or N to Drop the Lowest Grade.")
    exit()

# Variables to hold the numerator sum and divisor count
fSumDMA = 0.0
iDivisorDMA = 4

# Determine calculation logic based on Drop Lowest choice
if strDropDMA == "Y":
    # Efficiently find and drop the lowest grade without using min() or lists
    if iTest1DMA <= iTest2DMA and iTest1DMA <= iTest3DMA and iTest1DMA <= iTest4DMA:
        fSumDMA = float(iTest2DMA + iTest3DMA + iTest4DMA)
    elif iTest2DMA <= iTest1DMA and iTest2DMA <= iTest3DMA and iTest2DMA <= iTest4DMA:
        fSumDMA = float(iTest1DMA + iTest3DMA + iTest4DMA)
    elif iTest3DMA <= iTest1DMA and iTest3DMA <= iTest2DMA and iTest3DMA <= iTest4DMA:
        fSumDMA = float(iTest1DMA + iTest2DMA + iTest4DMA)
    else:
        fSumDMA = float(iTest1DMA + iTest2DMA + iTest3DMA)
    iDivisorDMA = 3
else:
    # Drop Lowest = N, sum all 4 test scores
    fSumDMA = float(iTest1DMA + iTest2DMA + iTest3DMA + iTest4DMA)
    iDivisorDMA = 4

# Calculate the average exactly once as a float data type
fAverageDMA = fSumDMA / iDivisorDMA

# Determine letter grade using efficient if/elif/else statements
if fAverageDMA >= 97.0:
    strGradeDMA = "A+"
elif fAverageDMA >= 94.0:
    strGradeDMA = "A"
elif fAverageDMA >= 90.0:
    strGradeDMA = "A-"
elif fAverageDMA >= 87.0:
    strGradeDMA = "B+"
elif fAverageDMA >= 84.0:
    strGradeDMA = "B"
elif fAverageDMA >= 80.0:
    strGradeDMA = "B-"
elif fAverageDMA >= 77.0:
    strGradeDMA = "C+"
elif fAverageDMA >= 74.0:
    strGradeDMA = "C"
elif fAverageDMA >= 70.0:
    strGradeDMA = "C"
elif fAverageDMA >= 67.0:
    strGradeDMA = "D+"
elif fAverageDMA >= 64.0:
    strGradeDMA = "D"
elif fAverageDMA >= 60.0:
    strGradeDMA = "D-"
else:
    strGradeDMA = "F"

# Output results formatted to 1 decimal place
print(strNameDMA + " test average is: " + format(fAverageDMA, ".1f"))
print("Letter Grade for the test is: " + strGradeDMA)