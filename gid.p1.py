print("welcome to the tip calculator!")
bill = int(input("what was the total bill ?"))
tip = int(input(" how much tip would you like to give ? "))
split =int(input("how many people to splite the bill ?"))
total_payment = (bill + tip)/split
amount = round(total_payment,2)
print(f"your bill is {bill},your tip is {tip},you splited along{split},each person should pay {amount} should pay")
#its used in billsplitting among your frinds useing a simple python codes 
