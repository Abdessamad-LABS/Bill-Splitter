bill_cost=abs(float(input("how  much is the bill? $")))
the_tip_price =abs(float(input("How much tip would you like to give? 10, 12, or 15 precent? ")))
total_bill=bill_cost*(1+the_tip_price/100)
people_splited=abs(int(input("How many people to split the bill?")))

each_one=total_bill/people_splited
print(f"Each person should pay: $",round(each_one,2))