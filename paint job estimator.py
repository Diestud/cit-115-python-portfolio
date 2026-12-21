# Name: Diego Aguasvivas
# Assignment: Paint Estimator
# Reflection:
# Share what you liked about this assignment?
# I liked breaking the program down into smaller functions and seeing how the program automatically creates a formatted text file with the customer's estimate.
#
# Share what you struggled with?
# I struggled a bit with passing the right parameters between functions without using global variables and making sure the validation loop handled both non-numeric and negative inputs.
#
# Explain in your own words what a function is and how to code and use one?
# A function is a reusable block of code that performs a specific task. You code one using the def keyword, a name, and parameters in parentheses, and you use it by calling its name and passing the required arguments.
#
# In your own words share 2 reasons why you should code functions:
# 1. Functions make code easier to read, organize, and debug by breaking big problems into smaller pieces.
# 2. Functions allow you to reuse the same logic multiple times without repeating code.

import math


def getFloatInput(sPromptDMA):
    """Prompts the user for a positive, non-zero float with validation."""
    fValueDMA = 0.0
    while fValueDMA <= 0:
        try:
            fValueDMA = float(input(sPromptDMA))
            if fValueDMA <= 0:
                print("Error: Please enter a positive number greater than zero.")
        except ValueError:
            print("Error: Input must be a valid numeric value.")
    return fValueDMA


def getGallonsOfPaint(fWallSpaceDMA, fFeetPerGallonDMA):
    """Returns the number of whole gallons needed, rounded up."""
    iTotalGallonsDMA = math.ceil(fWallSpaceDMA / fFeetPerGallonDMA)
    return iTotalGallonsDMA


def getLaborHours(fLaborHoursPerGallonDMA, iTotalGallonsDMA):
    """Returns the total labor hours required as a float."""
    fTotalLaborHoursDMA = fLaborHoursPerGallonDMA * iTotalGallonsDMA
    return fTotalLaborHoursDMA


def getLaborCost(fLaborHoursDMA, fLaborChargePerHourDMA):
    """Returns the total labor cost as a float."""
    fTotalLaborCostDMA = fLaborHoursDMA * fLaborChargePerHourDMA
    return fTotalLaborCostDMA


def getPaintCost(iTotalGallonsDMA, fPaintPriceDMA):
    """Returns the total paint cost as a float."""
    fTotalPaintCostDMA = iTotalGallonsDMA * fPaintPriceDMA
    return fTotalPaintCostDMA


def getSalesTax(sStateDMA):
    """Returns the sales tax rate based on the state abbreviation."""
    sStateUpperDMA = sStateDMA.strip().upper()
    if sStateUpperDMA == "CT":
        return 0.06
    elif sStateUpperDMA == "MA":
        return 0.0625
    elif sStateUpperDMA == "ME":
        return 0.085
    elif sStateUpperDMA == "NH":
        return 0.0
    elif sStateUpperDMA == "RI":
        return 0.07
    elif sStateUpperDMA == "VT":
        return 0.06
    else:
        return 0.0


def showCostEstimate(iGallonsDMA, fLaborHoursDMA, fPaintCostDMA, fLaborCostDMA, fTaxAmountDMA, fTotalCostDMA, sLastNameDMA):
    """Displays the formatted cost estimate to the screen and writes it to a file."""
    sOutputDMA = (
        f"Gallons of paint: {iGallonsDMA}\n"
        f"Hours of labor: {fLaborHoursDMA:,.1f}\n"
        f"Paint charges: ${fPaintCostDMA:,.2f}\n"
        f"Labor charges: ${fLaborCostDMA:,.2f}\n"
        f"Tax: ${fTaxAmountDMA:,.2f}\n"
        f"Total cost: ${fTotalCostDMA:,.2f}"
    )

    print(sOutputDMA)

    sFileNameDMA = f"{sLastNameDMA}_PaintJobOutput.txt"
    oOutFileDMA = open(sFileNameDMA, "w")
    oOutFileDMA.write(sOutputDMA + "\n")
    oOutFileDMA.close()

    print(f"File: {sFileNameDMA} was created.")


def main():
    # Gather and validate numeric inputs
    fWallSpaceDMA = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceDMA = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonDMA = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallonDMA = getFloatInput("How many labor hours per gallon: ")
    fLaborChargePerHourDMA = getFloatInput("Labor charge per hour: ")

    # Gather string inputs
    sStateDMA = input("State job is in: ")
    sLastNameDMA = input("Customer Last Name: ")

    # Perform calculations using functions
    iGallonsDMA = getGallonsOfPaint(fWallSpaceDMA, fFeetPerGallonDMA)
    fLaborHoursDMA = getLaborHours(fLaborHoursPerGallonDMA, iGallonsDMA)
    fPaintCostDMA = getPaintCost(iGallonsDMA, fPaintPriceDMA)
    fLaborCostDMA = getLaborCost(fLaborHoursDMA, fLaborChargePerHourDMA)
    fTaxRateDMA = getSalesTax(sStateDMA)
    fTaxAmountDMA = (fPaintCostDMA + fLaborCostDMA) * fTaxRateDMA
    fTotalCostDMA = fPaintCostDMA + fLaborCostDMA + fTaxAmountDMA

    # Display estimate and generate output file
    showCostEstimate(iGallonsDMA, fLaborHoursDMA, fPaintCostDMA, fLaborCostDMA, fTaxAmountDMA, fTotalCostDMA, sLastNameDMA)


main()