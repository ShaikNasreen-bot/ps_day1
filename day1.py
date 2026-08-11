# ----chocolates and reamining amount--------

amount=int(input("Enter your amount here : "))
Chocolates_amount=int(input("Enter your rate here:"))
number_choc=amount//Chocolates_amount
amount_left=amount%Chocolates_amount
print("Your total no of chocolates:", number_choc);
print("Your money left:" ,amount_left );
 
# ---------current bill * units ---------

units=int(input("Enter your units here : "))
if units <=10 :
    amount= (units*7)
elif units <=50:
    amount = 10*5 + (units-10)*10
else:
    amount = 10*5 + 40*10 + (units-50)*12
print(amount)    

