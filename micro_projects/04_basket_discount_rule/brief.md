# 04 — Basket Discount Rule

## Problem
A shop has agreed to give a 10% discount when a customer's entire basket subtotal is at least N5,000. The cashier needs to apply the rule consistently.

## Your task
Calculate the two item line totals and basket subtotal. Use a conditional to apply a 10% basket discount if the subtotal is N5,000 or more; otherwise the discount is zero. Display subtotal, discount and amount due.

## Test data
- Water: N200 each, quantity 12
- Bread: N500 each, quantity 8
- Discount rule: 10% of basket when subtotal >= N5,000

## Success checks
- Adds line totals before testing the basket threshold.
- Applies discount once to the basket, not separately per item.
- Uses an inclusive threshold (exactly N5,000 qualifies).
- Displays the amount after discount.

**Try next:** Test a basket of exactly N5,000 and one of N4,999. Explain the difference.