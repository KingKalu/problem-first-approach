# 08 — Low-Stock Alert

## Problem
A provision shop wants to reorder products before they run out. A cashier records stock at the start of the day and how many units were sold.

## Your task
Calculate stock remaining after sales. If remaining stock is 5 or fewer, print a restock warning; otherwise report that stock is sufficient.

## Test scenarios
- Starting stock 10, sold 7 (low stock).
- Starting stock 10, sold 3 (not low stock).

## Success checks
- Remaining stock = starting stock − sold quantity.
- Compares the remaining amount with the inclusive threshold of 5.
- Warning/report includes the remaining quantity.

**Try next:** Test remaining stock exactly 5 and explain why that case matters.