# Lesson 01: The shop’s daily sales
## From one product to a small, explainable calculator
**Student handout • Discover, build, test**

> Work through the problem before code. Independent challenges intentionally include no solutions.

## 1–4. Begin with the problem
Mama Ada runs a small provision store. At closing time, she wants to know the sales value of products sold, but calculates by hand and sometimes makes arithmetic mistakes. A repeatable calculation could help her review the day and answer questions.

First define “money made.” This lesson calculates **sales revenue** from listed items. It does not calculate profit (we would need costs and expenses) or model credit, returns, tax, or stock.

**By the end you should be able to:** describe a calculation as data + rule + result; name and store a value; distinguish text, whole numbers and decimal numbers; calculate line and combined totals; read and display input; make a threshold decision; write and call a function; and test ordinary and boundary cases.

### Explore before code
- Who uses this program, and what decision will today’s total support?
- What facts are needed for one item? Which facts change each day?
- Water costs N200 and 12 bottles sell. What is the line total? How can you check?
- If bread sells too, how should its result combine with water’s?
- What could “money made” mean besides sales revenue? What is outside our first version?
- What should happen if someone enters words for a price, or a negative quantity?

### 5. Your initial attempt (no code yet)
On paper calculate water: N200 × 12; bread: N500 × 8; eggs: N150 × 20. Add the line totals. Write the steps in plain language. If bread quantity changes, which steps need repeating? Do not look for syntax yet.

| Inputs | Process | Output |
|---|---|---|
| Product price and quantity sold for each item. | Multiply each price by quantity; add the line totals. Later apply an explicit discount policy. | Line total and daily sales total in naira. |

## 6–8. Discover concepts in sequence
### Stage A — One item needs a remembered value
A **variable** is a name connected to a value while the program runs. It exists because calculations need to refer to changing facts without repeating unexplained numbers. Give it a meaningful name. Variables help when values are reused or updated; avoid cryptic names or storing data you never need.

```python
price_of_water = 200
quantity_sold = 12
total_from_water = price_of_water * quantity_sold
print(f"Money from water: N{total_from_water}")
```

Expected display: **Money from water: N2400**. The equals sign assigns a value to a name. `*` multiplies, `+` adds, `-` subtracts, `/` divides. Parentheses can clarify intended order.

### Stage B — The computer must know what kind of value it has
A **data type** describes what a value is and which operations make sense. `200` is an integer (`int`), `10.5` a decimal number (`float`), and `"Water"` text (`str`). Types make meaning explicit. Adding text is not the same as numeric addition. Use whole numbers for counts. In real financial software, represent money deliberately (for example integer kobo or `Decimal`), not with careless binary floats.

### Stage C — Repeat per item, then combine
A product line total is unit price × quantity. Daily sales estimate is the sum of line totals. This replaces repeated manual work with a checkable procedure. It still excludes returns, credit, discounts, taxes, and expenses unless we define them.

```python
water_total = 200 * 12
bread_total = 500 * 8
eggs_total = 150 * 20
daily_total = water_total + bread_total + eggs_total
print(f"Daily sales: N{daily_total}")
```

Predict before running. If water quantity doubles, only its line value changes. Estimate and check each intermediate result.

### Stage D — Let the clerk provide today’s values
**Input/output** connects a program to a person. Input receives information; output communicates a result. Python’s `input()` returns text (`str`), even when digits are typed. Convert to a number before arithmetic and label results for the reader.

```python
name = input("Product name: ")
price_text = input("Price per item (N): ")
qty_text = input("Quantity sold: ")
price = int(price_text)
quantity = int(qty_text)
total = price * quantity
print(f"{name}: {quantity} x N{price} = N{total}")
```

This assumes whole-naira prices and whole-number quantities. `int("two hundred")` raises `ValueError`; conversion is not validation. Do not silently accept invalid prices.

### Stage E — Apply a policy only when it applies
Suppose the shop agrees: **10% off a product line when its subtotal is at least N5,000**. A **conditional** selects a path based on a true/false test. It exists to express a real business rule; first clarify whether the threshold includes equality and whether the rule applies per line or basket.

```python
subtotal = price * quantity
if subtotal >= 5000:
    discount = subtotal * 0.10
    total = subtotal - discount
else:
    discount = 0
    total = subtotal
print(f"Subtotal: N{subtotal}; discount: N{discount:.0f}; total: N{total:.0f}")
```

`>=` means greater than or equal to. Test N4,999, N5,000 and N5,001. The exact boundary reveals misunderstandings. This is a beginner demonstration; real money handling requires appropriate numeric types and explicit rounding.

### Stage F — Give a repeated calculation a name
A **function** packages a named task. Parameters are inputs; `return` sends a result back to the caller. Functions help avoid duplicated logic, enable focused testing, and organize a program. Use one for a clear reusable task; avoid splitting tiny one-off expressions into confusing fragments.

```python
def line_total(price, quantity):
    return price * quantity

water = line_total(200, 12)
print(water)  # 2400
```

Python creates the function when it executes `def`; the body runs when called. Arguments 200 and 12 are bound to `price` and `quantity`; `return` hands the calculation back. Returning is not the same as printing.

## 9–12. Combine and test
```python
def line_total(price, quantity):
    return price * quantity

def after_discount(subtotal):
    if subtotal >= 5000:
        discount = subtotal * 0.10
        return subtotal - discount, discount
    return subtotal, 0

subtotal = line_total(500, 12)
total, discount = after_discount(subtotal)
print(f"Subtotal N{subtotal}; discount N{discount:.0f}; total N{total:.0f}")
```
Expected: subtotal N6000; discount N600; total N5400. Two returned values are unpacked into two names. This example handles one line; before changing it to basket-wide discounts, clarify the business policy.

| Step | Do this | Check yourself |
|---|---|---|
| 1 | Write inputs and expected result for one sale. | Can you calculate by hand? |
| 2 | Name price, quantity and subtotal. | Do names reveal meaning? |
| 3 | Multiply price by quantity. | Does it match your hand calculation? |
| 4 | Read input and convert text. | What type does `input()` return? |
| 5 | Add a stated threshold rule. | Test below, at and above. |
| 6 | Move repeated calculation into a function. | Can you call it with different values? |
| 7 | Compare output with a hand-worked case. | Can you explain each line? |

### Common mistakes and debugging
- Type error or unexpected text behavior: inspect types; `input()` returns `str`. Convert after checking expected input.
- Wrong total: calculate each line by hand; verify multiplication before addition; temporarily print labelled intermediate values.
- Wrong discount at N5,000: inspect `>=` versus `>` and test the boundary.
- `NameError`: check spelling and whether a value is assigned before use.
- `IndentationError`: consistently indent lines belonging to `if`, `else` and `def`.
- Correct demo does not mean correct business software: ask about returns, discount scope, fractional money and meaning of sales.

## 13. Guided exercise
Calculate rice at N1,250 per bag, 3 bags; soap at N450 each, 6 soaps. First write inputs, process, output and hand calculation. Implement with named values, predict and verify. Explain why sales are not profit. Ask hints progressively and record whether work was independent or guided.

## 14. Independent challenges (no solutions here)
| Level | Challenge |
|---|---|
| 1 — Understanding | Price N300, quantity 7. Write the expression, predicted product and useful variable names. Explain `int`, `float` and `str` with shop examples. |
| 2 — Application | 4 tins at N850 each and 2 packets at N275 each. Design named calculations for combined sales; no discounts. |
| 3 — Problem solving | Policy: 5% discount applies only when basket subtotal is **more than** N10,000. Design below/at/above test cases; describe the decision in plain English before coding. |
| 4 — Engineering challenge | Build an interactive calculator for two products. Ask names, prices and quantities; calculate line and daily totals; apply Level 3 basket policy; print a clear summary. Test normal and boundary cases. |
| 5 — Extension | Investigate why financial programs avoid `float` for money. Propose naira/kobo representation and explain rounding tests; cite a source or show an experiment. |

## 15. Real-world extension and knowledge check
What would Mama Ada need for trustworthy closing reports? Think multiple sales of one product, returns, credit, expenses, saved records, stock and audit trail. Pick one addition and write a requirement plus expected example. Do not build all at once.

Answer without running code: What does `input()` return? Why convert? What is a parameter? What does `return` do? Why test the exact threshold? What can a sales total tell us—and not tell us? Predict a changed output, run and explain.

## 16. Reflection
- Which step did you reason out independently? Which needed a hint?
- Describe an error and how you narrowed down its cause.
- What assumption did you make about the shop or discount?
- Can you explain the code without reading each line aloud? What will you improve?

## 17–18. Homework and next class
Submit your plan/pseudocode, program, at least three tests (below/at/above if using discount), and your own explanation. Label independent, guided and AI-assisted parts. Do not submit an AI-generated solution as evidence of independent skill. Next class extends one calculation into multiple products and a receipt-like summary, then investigates retaining and validating daily sales.

> Use fictional practice data only. This is a learning prototype, not accounting software: no persistence, audit controls, tax treatment, returns or robust decimal-money handling.
