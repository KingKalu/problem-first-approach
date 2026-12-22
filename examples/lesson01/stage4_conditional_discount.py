"""Stage 4 — Apply the agreed 10% rule at a line subtotal of N5000+.
This stage introduces a decision, not functions or loops yet.
"""
price = 500
quantity = 12
subtotal = price * quantity

if subtotal >= 5000:
    discount = subtotal * 0.10
    total = subtotal - discount
else:
    discount = 0
    total = subtotal

print(f"Subtotal: N{subtotal}")
print(f"Discount: N{discount:.0f}")
print(f"Total: N{total:.0f}")
# Expected: subtotal N6000, discount N600, total N5400.
# Change quantity to 8 (N4000) and 10 (N5000) to test below and at threshold.
