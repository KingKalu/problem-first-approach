# 12 — Save a Closing Report

## Problem
A shop’s daily summary disappears when the program closes. The owner wants a simple text record to review later.

## Your task
Create a text file named `closing_report.txt` containing a fixed practice report with date, revenue, expenses, and net amount. Read the file back and display its contents, or at minimum verify it was written and report the file name. Use only fictional practice data.

## Test data
- Date: 2026-05-18
- Sales revenue: N9,400
- Expenses: N2,300
- Net amount: N7,100

## Success checks
- Writes the expected information to `closing_report.txt` (not merely to the screen).
- Opens the file with a context manager (`with open(...)`) if taught.
- Can explain the difference between temporary program values and data saved in a file.
- Does not overwrite real business records or store sensitive customer data.

**Try next:** Run the program twice and observe whether it replaces or appends. Choose and explain which behavior is appropriate for a daily report.