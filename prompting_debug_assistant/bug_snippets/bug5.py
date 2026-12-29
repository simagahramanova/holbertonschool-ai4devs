def total_prices(prices):
    total = 0

    for price in prices:
        total += price

    return total


cart = ["12.50", "4.25", "8.00"]
subtotal = total_prices(cart)
tax_rate = 0.08
tax = subtotal * tax_rate

print("Subtotal:", subtotal)
print("Tax:", tax)
print("Total:", subtotal + tax)
