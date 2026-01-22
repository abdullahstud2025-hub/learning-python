# Write a function bill(amount) that adds 5% GST and returns the final bill.

def bill(amount):
    gst = amount * 0.05 #gst 
    final_bill = amount + gst
    return final_bill

amount = int(input("Enter amount: "))
print("final bill with 5% gst is ",bill(amount))
    