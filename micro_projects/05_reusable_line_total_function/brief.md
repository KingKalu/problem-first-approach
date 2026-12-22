# 05 — Reusable Line-Total Function

## Problem
A cashier calculates many product lines using the same price-times-quantity rule. Duplicated calculations are easy to mistype.

## Your task
Create a function named `line_total` that receives a price and quantity and returns the multiplication result. Call it for each of the three products below, then add and display results. You may keep three explicit calls; loops are not required.

## Test data
- Water: N200 × 12
- Bread: N500 × 8
- Eggs: N150 × 20

## Success checks
- Function definition has two useful parameters.
- The function returns (does not merely print) the line amount.
- Caller uses returned amounts and calculates the combined total.
- Can explain the difference between a parameter and a supplied argument.

**Try next:** Call the function with quantity 0. What result should be returned?