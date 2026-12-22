"""Stage 6 — Complete mini shop calculator (input + validation + functions).
Concepts combined: variables, types, arithmetic, input/output,
conditionals, functions. Handles invalid input gracefully.
"""
def line_total(price, quantity):
    return price * quantity

def apply_discount(subtotal):
    """Return (final total, discount) for the stated line-level rule."""
    if subtotal >= 5000:
        discount = subtotal * 0.10
        return subtotal - discount, discount
    return subtotal, 0

def ask_positive_int(prompt):
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number, e.g. 12")
            continue
        if value < 0:
            print("Please enter 0 or more.")
            continue
        return value

def main():
    print("=== Mama Ada Provision Store ===")
    name = input("Product name: ").strip() or "Item"
    price = ask_positive_int("Price per item (N): ")
    qty = ask_positive_int("Quantity sold: ")
    sub = line_total(price, qty)
    total, discount = apply_discount(sub)
    print(f"{name}: {qty} x N{price} = N{sub}")
    if discount:
        print(f"Discount (10%): -N{discount:.0f}")
    print(f"Total to pay: N{total:.0f}")

if __name__ == "__main__":
    main()
