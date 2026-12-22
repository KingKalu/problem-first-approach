# 10 — Clean a Customer Name on a Receipt

## Problem
A clerk types customer names with accidental spaces or inconsistent letter case. The receipt should display the name neatly.

## Your task
Ask for a customer name, remove spaces at the beginning/end, and display it in title case on the receipt. Keep the original data private; this is only a display-formatting exercise.

## Test input
`  ada okafor  ` (two spaces before and after)

## Success checks
- Uses string operations to clean outer whitespace and format the name.
- Displays `Ada Okafor` in the output.
- Does not claim that title-casing is always correct for every person’s preferred name spelling.

**Try next:** Test a single-word name and an already correctly formatted name.