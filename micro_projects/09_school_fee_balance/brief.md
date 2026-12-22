# 09 — School Fee Balance

## Problem
A school administrator needs to tell a guardian how much remains on a learner’s term fees and whether the fees are fully paid.

## Your task
Calculate balance from total fees and amount paid. Report `PAID` when balance is zero, otherwise report `BALANCE DUE` and the amount. Use the test cases below.

## Test scenarios
1. Fees N85,000; paid N60,000.
2. Fees N85,000; paid N85,000.

## Success checks
- Calculates fees minus amount paid.
- Uses a condition for fully paid versus balance due.
- Does not call the first case fully paid.
- Could identify a useful validation rule: payment should not exceed fees unless overpayment/refund behavior is defined.

**Try next:** Decide and document how to handle an overpayment; do not assume silently.