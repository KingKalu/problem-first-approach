# 06 — Check the Customer’s Change

## Problem
A customer’s items cost N4,200. The cashier needs to know whether the customer gave enough cash and, if so, how much change is due.

## Your task
Store the amount due and amount paid. If payment is enough, calculate and display change. Otherwise display how much more the customer owes. Test both scenarios.

## Test scenarios
1. Amount due N4,200; amount paid N5,000.
2. Amount due N4,200; amount paid N4,000.

## Success checks
- Uses a comparison to select the correct message.
- Does not report a negative amount as “change.”
- For insufficient payment, reports the shortfall as amount due minus amount paid.

**Try next:** What should happen if the customer pays exactly N4,200?