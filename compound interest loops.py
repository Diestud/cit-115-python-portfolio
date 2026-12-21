#Name: Diego Aguasvivas
#Assignment: Compound Interest with Loops

# Prompt for Original Deposit with validation
while True:
    try:
        fDepositDMA = float(input("What is the Original Deposit (positive value): "))
        if fDepositDMA <= 0:
            print("Input must a positive numeric value")
        else:
            break
    except ValueError:
        print("Input must a positive numeric value")

# Prompt for Interest Rate with validation
while True:
    try:
        fInterestRateDMA = float(input("What is the Interest Rate (positive value): "))
        if fInterestRateDMA <= 0:
            print("Input must a positive numeric value")
        else:
            break
    except ValueError:
        print("Input must a positive numeric value")

# Prompt for Number of Months with validation
while True:
    try:
        iMonthsDMA = int(input("What is the Number of Months (positive value): "))
        if iMonthsDMA <= 0:
            print("Input must a positive numeric value")
        else:
            break
    except ValueError:
        print("Input must a positive numeric value")

# Prompt for Goal Amount with validation
while True:
    try:
        fGoalDMA = float(input("What is the Goal Amount (can enter 0 but not negative)): "))
        if fGoalDMA < 0:
            print("Input must 0 or greater")
        else:
            break
    except ValueError:
        print("Input must 0 or greater")

# Calculate Monthly Interest Rate
fMonthlyRateDMA = (fInterestRateDMA / 100.0) / 12.0
fCurrentBalanceDMA = fDepositDMA

# 1st Loop: Calculate and display compounded interest for the specified number of months
for iMonthDMA in range(1, iMonthsDMA + 1):
    fMonthlyInterestDMA = fCurrentBalanceDMA * fMonthlyRateDMA
    fCurrentBalanceDMA += fMonthlyInterestDMA
    print("Month: " + str(iMonthDMA) + " Account Balance is: $ " + format(fCurrentBalanceDMA, ",.2f"))

# 2nd Loop: Predict how many months to reach the Goal Amount (if a goal was set)
if fGoalDMA > 0:
    iGoalMonthsDMA = 0
    fGoalBalanceDMA = fDepositDMA
    
    # Keep looping until the simulated balance reaches or exceeds the goal
    while fGoalBalanceDMA < fGoalDMA:
        fGoalBalanceDMA += (fGoalBalanceDMA * fMonthlyRateDMA)
        iGoalMonthsDMA += 1
        
    print("It will take: " + format(iGoalMonthsDMA, ",d") + " months to reach the goal of $ " + format(fGoalDMA, ",.2f"))
