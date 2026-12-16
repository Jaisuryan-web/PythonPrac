value1 = int(input("Enter a Value for Value1:"))
value2 = int(input("Enter a Value for Value2:"))
if value1 % value2 == 0:
    quotient = int(value1 / value2)
    remainder = 0
elif divmod(value1, value2)[0] == 0:
    quotient = float(value1 / value2)
    remainder = 0
else:
    quotient, remainder = divmod(value1, value2)

print("The Quotient And Remainder of the Value1 & Value2 are", (quotient, remainder))