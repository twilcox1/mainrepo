def main():




amount_due = 50

while amount_due > 0:
    print(amount_due)
    amount_paid = input("Insert Coin: ")
    if amount_paid == 25:
        amount_due = amount_due - 25
        return
    elif amount_paid == 10:
        amount_due = amount_due - 10
        return
    elif amount_paid == 5:
        amount_due = amount_due - 5
        return



