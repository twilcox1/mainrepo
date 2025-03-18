amount_due = 50
while True:
    print(f"amount_due:", amount_due)
    paid = int(input("Insert Coin: "))
    if (paid == 25 or paid == 10 or paid == 5) and amount_due > 0:
        amount_due -= paid
    elif amount_due <= 0:
         print(f"change due: {abs(amount_due)}")
         break












##amount_due = 50
##change_due = 0

##while amount_due > 0:
##    print(f"amount due: {amount_due}")
##    amount_paid = int(input("Insert Coin: "))
##    if amount_paid == 25:
##        amount_due -= 25
##    elif amount_paid == 10:
##        amount_due -= 10
##    elif amount_paid == 5:
##        amount_due -= 5

##    else:
##        print("please input a valid option")






