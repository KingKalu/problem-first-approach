"""Stage 5 — Name repeated calculations with functions.
No loops or collection concepts are needed yet.
"""
def line_total(price, quantity):
    """Return the money for one product line (before discount)."""
    return price * quantity

def apply_discount(subtotal):
    """Return (total, discount); 10% off when subtotal >= N5000."""
    if subtotal >= 5000:
        discount = subtotal * 0.10
        return subtotal - discount, discount
    return subtotal, 0

def main():
    water_subtotal = line_total(200, 12)
    water_total, _ = apply_discount(water_subtotal)
    bread_subtotal = line_total(500, 12)
    bread_total, _ = apply_discount(bread_subtotal)
    egg_subtotal = line_total(150, 20)
    egg_total, _ = apply_discount(egg_subtotal)
    daily_total = water_total + bread_total + egg_total
    print(f"Water: N{water_subtotal} -> N{water_total:.0f}")
    print(f"Bread: N{bread_subtotal} -> N{bread_total:.0f}")
    print(f"Eggs: N{egg_subtotal} -> N{egg_total:.0f}")
    print(f"GRAND TOTAL: N{daily_total:.0f}")

if __name__ == "__main__":
    main()
# Expected grand total: N2400 + N5400 + N3000 = N10800
