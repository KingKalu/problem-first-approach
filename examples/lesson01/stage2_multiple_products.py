"""Stage 2 — Multiple products and quantities.
Concept: More variables + arithmetic operators (+, -, *, /).
"""
price_of_water = 200
quantity_of_water = 12
price_of_bread = 500
quantity_of_bread = 8
price_of_eggs = 150
quantity_of_eggs = 20

total_water = price_of_water * quantity_of_water      # 2400
total_bread = price_of_bread * quantity_of_bread      # 4000
total_eggs = price_of_eggs * quantity_of_eggs         # 3000

daily_total = total_water + total_bread + total_eggs  # 9400
print(f"Water: N{total_water}")
print(f"Bread: N{total_bread}")
print(f"Eggs:  N{total_eggs}")
print(f"Daily total: N{daily_total}")
# Expected daily total: N9400
