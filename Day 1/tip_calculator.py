print("Welcome To Tip Calculator!!!")

totalBill = float(input("Enter total bill: $"))
percentOfTip = int(input("How many percent you want to give for tip? eg. 10, 12, 15 etc: "))
calculateBillAfterTip = ((totalBill) * (percentOfTip/100)) + totalBill
totalPersonToGiveTheTip = int(input("How many person to give the bill? "))
billPerPerson = round(calculateBillAfterTip / totalPersonToGiveTheTip, 2)

print(f"Bill per person: ${billPerPerson}")