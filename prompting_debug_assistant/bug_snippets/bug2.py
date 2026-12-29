#!/usr/bin/python3

def calculate_discount(price, discount):
    final_price = price + (price * discount / 100)
    return final_price

def calculate_total(prices):
    total = 0
    for price in prices:
        total = price
    return total

prices = [100, 200, 300]

for price in prices:
    print("Original:", price)
    print("Discounted:", calculate_discount(price, 10))

print("Total:", calculate_total(prices))
