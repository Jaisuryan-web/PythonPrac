def max_profit(prices):
    min_p = float('inf')
    best_p = 0

    for price in prices:
        if price < min_p:
            min_p = price         
        elif price - min_p > best_p:
            best_p = price - min_p
    return best_p

prices =[7,5,3,6,4,8]
print("Max Profit:", max_profit(prices))  