"""Stage 3 — Ask the user instead of hard-coding numbers.
Concept: input() and print(). input() always returns text (str),
so we convert with int() before doing maths.
Run interactively: type numbers when prompted.
"""
print("=== Mama Ada Provision Store — Daily Sales ===")
name = input("Product name: ")
price_text = input("Price per item (N): ")
qty_text = input("Quantity sold: ")

price = int(price_text)
quantity = int(qty_text)
total = price * quantity

print(f"{name}: {quantity} x N{price} = N{total}")
# Example run: Product name: Water, Price 200, Qty 12 -> Water: 12 x N200 = N2400
