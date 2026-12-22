# 03 — Clerk-Entered Sale

## Problem
Prices and quantities change each day. Editing source code for every sale is inconvenient for the cashier.

## Your task
Ask the clerk for a product name, unit price in whole naira, and quantity. Calculate and display the line total. Convert numeric text before multiplying. For this first version, test only valid whole-number input; then describe what should happen for invalid text.

## Test input
Enter, in order: `Milk`, `750`, `4`.

## Success checks
- Prompts are understandable and identify naira/quantity.
- Recognizes that `input()` returns text and converts price/quantity to numbers.
- Displays the product and a correct line total.
- Can explain why invalid text should not silently become a price.

**Try next:** Run again with `Rice`, `1800`, `3`.