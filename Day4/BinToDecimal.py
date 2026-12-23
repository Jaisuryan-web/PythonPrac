binary_str = input("Enter a Binary Number: ")
decimal_val = int(binary_str, 2)
print(decimal_val)  

'''using loops logic
bin_str = input("Enter a Binary Number: ")
decimal_val = 0
power = 0
for i in range(len(bin_str)-1,-1,-1):
    decimal_val = decimal_val + int(bin_str[i]) * (2 ** power)
    power += 1
print(decimal_val)'''