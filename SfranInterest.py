
#SEPHORA FRANCOIS
#CODE: COMPOUND INTEREST



#1.PROMPT THE USER FOR THESE REQUIRED INPUT VALUES 
#DEPOSIT
while True:
    try:
        fDepositSF= float(input("What is the original Deposit (positive value) : "))
        if fDepositSF>0:
            break
        else:
            print("Input must a positive numeric value")
    except ValueError:
       print( "Input must a positive numeric value")


#INTEREST RATE PERCENTAGE
while True :
    try:
        fInterestSF=float(input("What is the Interest Rate  (positive value) : "))
        if fInterestSF >0:
            break
        else:
            print("Input must a positive numeric value")
    except ValueError:
       print( "Input must a positive numeric value")

        
#NUMBER OF MONTHS
while True:
    try:
        iMonthSF= int (input ("What is the number of Months (positive value ): "))
        if iMonthSF >=0:
            break
        else:
            print("Input must 0 or greater")
    except ValueError:
            print("Input must 0 or greater")

#GOAL
while True:
    try:
        iGoalSF= int( input ("What is the Goal Amount ( can enter 0 but not negative) : " ))
        if iGoalSF>=0:
            break
        else:
            print("Input must 0 or greater")
    except ValueError:
        print("Input must 0 or greater")

#3.CONVERT INTEREST RATE PERCENTAGE
dConvertSF= fInterestSF/ 100
fMonthlyInSF= dConvertSF / 12


#4.EXECUTE UP TO THE NUMBER OF MONTHS VARIABLE
fDepositRSF= fDepositSF
for iMonthIntSF in range(1, iMonthSF +1):
    fDepMonthSF= fDepositSF* fMonthlyInSF
    fDepositSF+= fDepMonthSF
    print(f"Month:  {iMonthIntSF}   Account Balance is : $  {fDepositSF:.2f}")


#5.PREDICT HOW MANY MONTHS IT WILL TAKE OF COMPOUNDING
fDepositSF= fDepositRSF
iGoalMonthSF =0
fMonthRateSF = (fInterestSF /100) / 12
while fDepositSF < iGoalSF:
    fDepMonthSF = fDepositSF * fMonthRateSF
    fDepositSF += fDepMonthSF
    iGoalMonthSF +=1
print(f"It will take:  {iGoalMonthSF:,}  months to reach the goal of $ {iGoalSF:.2f}")

    
