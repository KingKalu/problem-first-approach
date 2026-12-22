# Lesson 01: Instructor guide
## Facilitation, expected reasoning, hints, solutions and assessment
**Instructor material • Keep solution notes separate from the student handout**

> Purpose: help the learner own the path from a shop problem to an explainable Python calculator. Do not front-load syntax.

## Lesson at a glance
| Element | Plan |
|---|---|
| Learner / duration | Beginner; approximately 90–120 minutes, split if needed. Adapt to age, prior experience and pace. |
| Problem | Provision-store owner calculates daily sales manually. Clarify revenue versus profit and limit first scope. |
| Sequence | One product → variables/types → multiple lines/arithmetic → input/output and conversion → discount condition → reusable function → tests/validation discussion. |
| Materials | Paper/whiteboard, Python 3, examples in `examples/lesson01/`, optional calculator. |
| Evidence | Student plans inputs/process/output, predicts a calculation, implements a variation, traces a function, tests a threshold and explains support used. |
| Avoid | Syntax lecture; copying complete script; calling sales profit; introducing every collection/error concept prematurely. |

### Suggested flow
| Minutes | Activity |
|---|---|
| 10–15 | Context interview; student defines “money made.” |
| 10 | Paper calculation and pseudocode; predict results. |
| 15 | One product: values, names, multiplication, display. |
| 15 | Multiple products and sum; discuss changing data. |
| 15 | Interactive input/type conversion; surface invalid input. |
| 15 | Negotiate discount policy; condition and boundary tests. |
| 15 | Extract function; trace parameters/return and test calls. |
| 10–20 | Independent transfer, verbal defense, evidence and reflection. |

Check arithmetic confidence without assuming it. If multiplication or addition is uncertain, support it separately; do not misdiagnose it as a programming gap.

## Facilitation: reveal one need at a time
| Prompt | Listen for | Instructor move |
|---|---|---|
| “What does Mama Ada want to know?” | Distinguishes sales revenue from profit or asks what “makes” means. | Accept ambiguity; define first scope as sales value of items sold, with unmodeled policy excluded. Ask what extra information profit needs. |
| “What facts do we need for water?” | Unit price, quantity and multiplication. | Let learner write calculation. Ask how code can refer to each fact by meaning; then introduce variable. |
| “Now add bread and eggs. What repeats?” | Line total repeats; line totals add. | Learner predicts, calculates one line by hand, then uses names and arithmetic. |
| “How does tomorrow’s data enter?” | Prompt/input, text and conversion. | Ask what terminal returns. Demonstrate input text and conversion for expected whole numbers. |
| “What if subtotal reaches N5,000?” | A rule requires comparison and a branch. | Elicit inclusive/exclusive threshold and per-line/per-basket scope before `if`; test boundary. |
| “How avoid redoing the same calculation?” | Repeated task with clear inputs/output. | Introduce function only after need visible; student chooses name and predicts call/return. |
| “What if someone types ‘twelve’?” | Validation/exception requirement. | Show that `int()` can fail; treat validation as next requirement, not magic. Invite design. |

### Expected reasoning (not a script)
- Sales revenue needs quantities sold and selling prices; profit additionally needs costs and expenses.
- One line amount is price × quantity; several line amounts add.
- A function can accept price and quantity and return a line amount. Printing differs from returning.
- Input is text; conversion is needed before arithmetic. Invalid or negative entries need intentional behavior.
- Tests include ordinary cases and exactly N5,000. Clarify whether the discount is per line or basket.

## Progressive hint ladder
| Level | Use only if needed |
|---|---|
| 1 — Problem | “What would Mama Ada need to write on paper before working this out?” |
| 2 — Concept | “What program value can keep the unit price under a meaningful name?” |
| 3 — Implementation | “What operation combines price and quantity? How can you label the result and check it by hand?” |
| 4 — Tiny example | `price_of_water = 200`; `quantity_sold = 12`; `total = price_of_water * quantity_sold`. Ask learner to adapt and explain. |

Record highest hint and whether the learner continued independently. Hints are normal support, not failure.

## Concepts and common misconceptions
| Concept | Why / when useful | Misconception and response |
|---|---|---|
| Variable | Named value for later operations; meaningful names express business facts. | “Variable must change.” It can remain fixed for one run; reassignment is possible, not required. |
| Types | `int`/`float` are numeric; `str` is text. Operations depend on type. | “Digits are numbers.” Contrast `int("12")` and `"12"`; discuss what adding each means. |
| Arithmetic | Price × quantity, then sum lines. | Formula mistakes differ from syntax errors; calculate each intermediate by hand. |
| Input/output | `input()` receives text; `print()` communicates. | `input()` does not return an integer. Demonstrate conversion; invalid text can raise `ValueError`. |
| Conditional | `if/else` expresses a defined branching policy; `>=` includes equality. | Discount scope may be arbitrary. Ask student to restate policy and distinguish line/basket. |
| Function | Named reusable task; parameters receive values; return gives value to caller. | “return prints” / “def runs immediately.” Trace assignment and call separately. |
| Money | Demo keeps arithmetic accessible. Real finance needs precision, rounding and policy. | Do not endorse float for ledger. Later use integer kobo or `Decimal`, define quantization and test. |

### Internals, at beginner level
- Assignment binds a name to a value; right-hand expression is evaluated first.
- Python evaluates multiplication, then numeric addition.
- `input()` waits for text. `int()` may raise `ValueError` for invalid text.
- A comparison produces `True` or `False`; the matching indented branch runs.
- A function call binds arguments to parameters, runs the body, and returns a value; `return` ends that call.

## Debugging routine
Ask learner to reproduce, read the final traceback line, identify involved value, make one hypothesis, test, then rerun a known-good case. Encourage temporary labelled prints and remove them afterward. Avoid taking keyboard control unless accessibility requires it; narrate and ask permission.

## Demonstration solution (after discovery)
Per-line policy: 10% off if line subtotal is at least N5,000.
```python
def line_total(price, quantity):
    return price * quantity

def after_discount(subtotal):
    if subtotal >= 5000:
        discount = subtotal * 0.10
        return subtotal - discount, discount
    return subtotal, 0

for price, qty in [(200, 12), (500, 8), (500, 12)]:
    subtotal = line_total(price, qty)
    total, discount = after_discount(subtotal)
    print(f"N{subtotal} - N{discount:.0f} = N{total:.0f}")
```
Expected output:
```text
N2400 - N0 = N2400
N4000 - N0 = N4000
N6000 - N600 = N5400
```
`line_total` is a focused task. `after_discount` returns total and discount for transparent output. The loop just runs several cases; omit it if loops have not been introduced. This remains a teaching prototype: float demonstrates percentage only. Use integer kobo or `Decimal`, explicit rounding and tests in real financial work.

## Test matrix
| Case | Expected | Reason |
|---|---|---|
| N200 × 12 = N2,400 | No discount; N2,400. | Ordinary below threshold. |
| N500 × 10 = N5,000 | Discount applies; N500 discount if rule is “at least.” | Exact boundary distinguishes `>=` and `>`. |
| Price text “abc” | Robust version gives clear validation, no uncaught crash. | Conversion can fail. |
| Negative quantity | Reject unless returns are explicitly modeled. | Domain rule is required. |
| Fractional quantity | Clarify product-specific rule; discrete goods usually need whole count. | Validity is domain-specific. |

## Independent challenges: expected approaches (keep from learner until attempted)
| Level | Instructor solution / reasoning | Hint if needed |
|---|---|---|
| 1 | N300 × 7 = N2,100. Use price/quantity variables; `int` for whole count, `float` for decimal-rate demonstration, `str` for product name. | Hint 1 facts on paper; Hint 2 operation for one line. |
| 2 | 4 × 850 = N3,400; 2 × 275 = N550; combined = N3,950. No discount. | Calculate separately before combining. |
| 3 | “More than N10,000” means N10,000 does not qualify; test N10,000 and N10,001 plus below. Basket subtotal is tested. | Ask what “more than” means at equality. |
| 4 | Collect two items; calculate lines; sum basket; apply one basket rule after sum; print summary. Test normal and boundary. | Steps: collect, calculate, decide, display. Share formula only at hint 4. |
| 5 | Explain binary float approximation; propose integer kobo (N1.25 = 125 kobo) or `Decimal` plus rounding policy and tests. | Ask for experiment adding 0.1 repeatedly and source. |

## Assessment: evidence, not confidence
| Dimension | Beginning | Developing | Independent demonstration |
|---|---|---|---|
| Problem model | Needs questions to identify data. | Inputs/process/output with prompts. | Scope, assumptions and testable behavior. |
| Implementation | Copies / stepwise help. | Builds with hints. | Implements new variation and explains data flow. |
| Concept | Repeats terms. | Explains familiar example. | Explains purpose, traces, predicts and transfers. |
| Testing/debugging | Happy path only. | Tests suggested cases. | Chooses boundary, diagnoses and verifies fix. |
| Communication | Support unclear. | Explains some parts. | Defends decisions, limitations and I/G/AI contribution. |

Do not claim mastery from completion alone. Require fresh transfer and explanation. For AI-assisted work, close the tool and ask learner to trace, modify, and test code independently.

## Lesson evidence record
| Field | Record |
|---|---|
| Student / date / lesson | __________________________________________ |
| Concepts actually introduced | __________________________________________ |
| Exercises attempted / completed | __________________________________________ |
| Independent work (I) | __________________________________________ |
| Guided work, hint level (G) | __________________________________________ |
| AI assistance, verification (AI) | __________________________________________ |
| Can solve without assistance | __________________________________________ |
| Submission/commit/demo and tests | __________________________________________ |
| Code explanation / errors fixed | __________________________________________ |
| Strengths / improvement / next milestone | __________________________________________ |

### Guardian update
**Learned:** __________________________ **Problem/product:** ______________________
**Independently demonstrated:** _________________________________________________
**Evidence (tests, code, commit, demo):** _________________________________________
**Guided/AI-assisted portions:** _________________________________________________
**Strengths:** __________________ **Next practice area:** _________________________
**Next milestone:** _____________________________________________________________

Close by asking the student to change the threshold or add a product without copying. Observe planning, reasoned change, testing and explanation. Decide together whether to practise or move on.

# Instructor answer key: expected responses to every student prompt

Use this section after the student has attempted the corresponding question. These are reference answers, not a script: equivalent wording, sensible alternative assumptions, and correct arithmetic using a different approach should receive credit. Where the prompt is reflective or open-ended, assess evidence and reasoning rather than matching a sentence.

## A. Problem exploration questions

| Student prompt | A student is on the right track when they say / do |
|---|---|
| Who uses the program, and what decision will today’s total support? | Mama Ada or a trusted shop clerk uses it at closing to check the sales value for that day, answer questions, or compare against a sales record. They should identify a user and a useful decision, not just say “the computer.” Other reasonable users (owner, cashier) are acceptable. |
| What facts are needed for one item? Which change each day? | At minimum: product name (for a readable summary), unit selling price, and quantity sold. Price and quantity can vary by product/day; the name identifies the line. For a one-line arithmetic calculation, name is optional. |
| Water costs N200 and 12 bottles sell. What is the line total? How can you check? | N200 × 12 = N2,400. Check by repeated addition, grouping (12 × 2 hundreds), calculator, or estimation. A good estimate is around N2,000–N3,000. |
| If bread sells too, how should its result combine with water’s? | Calculate each line separately (bread price × bread quantity; water price × water quantity), then add the line totals to get a sales subtotal. This avoids mixing unit prices and quantities across different items. |
| What might “money made” mean besides revenue? What is out of scope? | It could mean revenue/sales, profit, cash collected, or net cash after expenses. This version counts selling price × quantity sold. Profit needs cost of goods and expenses (and a defined accounting treatment); cash collected differs with credit, returns, refunds, or unpaid balances. Tax, inventory, persistence and audit history are out of scope for this first calculator. |
| What should happen for words in a price or a negative quantity? | Reject invalid input with a clear, calm message and ask again or stop safely; do not calculate silently. A negative quantity should be rejected unless returns are explicitly represented as a separate transaction. “Words” cannot be converted to the expected number; `int()` raises `ValueError`. |

## B. Initial paper calculation and input/process/output

Expected calculations:

| Item | Calculation | Line sales |
|---|---:|---:|
| Water | N200 × 12 | N2,400 |
| Bread | N500 × 8 | N4,000 |
| Eggs | N150 × 20 | N3,000 |
| Daily total | N2,400 + N4,000 + N3,000 | **N9,400** |

An acceptable plain-language algorithm is: write down each item’s price and number sold; multiply those values to find that item’s sales; add all item sales; show the total in naira. If bread quantity changes, update the quantity and recalculate that bread line, then recompute the combined total. The student should recognize that hand-calculation and code follow the same rule.

| Input | Process | Output |
|---|---|---|
| Product selling price and quantity sold for each item; optionally name. | Multiply price by quantity for each product, then add the line amounts. | Labelled line amount(s) and total sales in naira. |

Names can differ (e.g. `bread_price`, `loaves_sold`). Look for meaningful names, not exact spelling.

## C. Predictions and concept questions in the lesson

| Prompt / check | Expected response |
|---|---|
| What does the one-product example display? | `Money from water: N2400`. The expression computes 200 × 12 = 2,400. |
| Predict the multiple-item example. | Water N2,400; bread N4,000; eggs N3,000; daily sales N9,400. |
| If water quantity doubles, what changes? | With price fixed at N200, quantity becomes 24 and water line becomes N4,800; the other lines remain unchanged; revised sum is N11,800. Student may first state only the affected line; prompt them to also recalculate the daily sum. |
| What type does `input()` return? Why convert? | `str` (text), even if typed characters are digits. Convert to an appropriate numeric type before arithmetic. If the student says “it returns what the user typed,” follow up: “What Python type is that?” |
| What if the user types `two hundred`? | `int("two hundred")` raises `ValueError`; the shown simple example does not handle it. Robust input must validate and give a clear retry/error path. |
| Meaning of `>=`? | “Greater than or equal to.” It makes the policy apply exactly at N5,000 as well as above it. |
| What happens at N4,999, N5,000, N5,001 under the lesson rule? | N4,999: no discount, total N4,999. N5,000: 10% discount N500, total N4,500. N5,001: mathematical discount N500.10, total N4,500.90 (subject to an explicitly defined money-rounding rule). The beginner output formats whole naira and is not a robust money implementation; surface this limitation rather than hiding it. |
| Why clarify discount scope? | Per-line and whole-basket thresholds can produce different results. The sample states per product line; the Level 3 challenge explicitly uses basket subtotal. Ask the learner to restate which amount is checked before coding. |
| What is a parameter in `line_total`? | `price` and `quantity` are parameter names: local inputs received by the function. In `line_total(200, 12)`, 200 and 12 are arguments supplied for those parameters. |
| What does `return` do? | Sends a value back to the caller and ends that function call. It does not display it; `print()` displays. A caller can assign or use the returned value. |
| What does the combined demonstration print? | Subtotal N6,000; discount N600; total N5,400. `after_discount` returns `(5400, 600)` and tuple unpacking assigns the two values to `total` and `discount`. |
| How can you call `line_total` twice? | For example, `water = line_total(200, 12)` and `bread = line_total(500, 8)`. Results are 2,400 and 4,000. Any valid two distinct calls and explanation show the idea. |
| Why compare with a hand-worked case? | It checks program behavior against an independently calculated expected result and can reveal formula, input, or coding errors. “It worked once” is weaker than a predicted test with known expected output. |

## D. Step-by-step implementation checks

1. **Inputs and expected result:** learner names price and quantity and calculates expected line total by hand before running code.
2. **Names:** suitable examples include `price`, `quantity`, `subtotal`, `water_price`, and `water_quantity`. Names should communicate role; exact identifiers are not required.
3. **Arithmetic:** multiplication first for a line, addition for several lines. For the opening examples, results match N2,400 / N4,000 / N3,000 / N9,400.
4. **Input conversion:** text from `input()` is converted to numeric form (`int` for this whole-naira/whole-count exercise) before multiplication. Student notes conversion can fail on invalid text.
5. **Threshold tests:** test just below, exactly at, and just above the threshold. Correct expected outcomes depend on the stated comparison (`>=` means threshold qualifies; `>` does not).
6. **Function extraction:** the function represents one clear reusable task and takes needed values as parameters. Student can call it with different values and describe what comes back.
7. **Comparison/explanation:** student predicts, runs and reconciles output with a hand calculation; they can identify at least one assumption or limitation.

## E. Guided exercise answer

Rice: N1,250 × 3 = N3,750. Soap: N450 × 6 = N2,700. Combined sales = **N6,450** (before any discount, because none is specified in this guided exercise). Inputs are each item’s unit price and quantity; process is multiply each pair then add; output is labelled sales total. Revenue is not profit: purchase costs and relevant expenses have not been subtracted. Accept a clear named-variable implementation even if naming and formatting differ.

## F. Independent challenges: complete reference solutions

### Level 1 — Understanding
Expected expression: `300 * 7`; result **2,100** (N2,100 in context). Example names: `price_per_item = 300`, `quantity = 7`, `line_total = price_per_item * quantity`. `int`: whole-number count or naira amount in this simplified example; `float`: decimal/rate such as 0.05 (with caveat about money accuracy); `str`: product name such as `"Rice"`. Accept other accurate shop-specific examples. Do not teach that `float` is safe money storage.

### Level 2 — Application
Tins: 4 × N850 = N3,400. Packets: 2 × N275 = N550. Combined sales: **N3,950**. Example:

```python
tins_total = 850 * 4
packets_total = 275 * 2
combined_sales = tins_total + packets_total
print(combined_sales)  # 3950
```

No discount is applied. Names and order of calculations may vary, but separate line totals should be evident.

### Level 3 — Problem solving
Plain-language rule: calculate basket subtotal; if it is strictly greater than N10,000, discount is 5% of the basket; otherwise discount is zero. Exactly N10,000 does **not** qualify. Suitable tests: N9,999 (no discount, final N9,999), N10,000 (no discount, final N10,000), N10,001 (discount N500.05, mathematical final N9,500.95 before the business’s rounding policy). A case well over, e.g. N12,000, yields N600 discount and N11,400 final. In code the comparison is `subtotal > 10000`, not `>=`. If student uses whole-naira output, ask them to state rounding assumptions.

### Level 4 — Engineering challenge
A valid approach asks for two product names, prices and quantities; converts/validates numeric values; calculates both line totals; sums them to one basket subtotal; applies the 5% rule **once to the basket**; and prints labelled lines, basket subtotal, discount and final total. Test both normal input and a boundary, especially N10,000 and a value above it. One possible reference implementation (share only after attempt):

```python
def line_total(price, quantity):
    return price * quantity

def basket_discount(subtotal):
    if subtotal > 10000:
        return subtotal * 0.05
    return 0

name1 = input("First product: ")
price1 = int(input("First price (N): "))
qty1 = int(input("First quantity: "))
name2 = input("Second product: ")
price2 = int(input("Second price (N): "))
qty2 = int(input("Second quantity: "))

line1 = line_total(price1, qty1)
line2 = line_total(price2, qty2)
basket = line1 + line2
discount = basket_discount(basket)
final_total = basket - discount
print(f"{name1}: N{line1}")
print(f"{name2}: N{line2}")
print(f"Basket: N{basket}; discount: N{discount:.2f}")
print(f"Total: N{final_total:.2f}")
```

This reference answer assumes valid whole-number inputs and displays the percentage result to two decimals; validation/robust monetary representation are extensions, not prerequisites unless taught. Test values could be line totals N6,000 + N4,000 = N10,000 (no discount) and N6,000 + N4,001 = N10,001 (discount N500.05; total N9,500.95). The student’s feature implementation should match the stated policy even if organized differently.

### Level 5 — Extension
Look for the learner to find that many decimal fractions (including 0.1) do not have exact finite binary floating-point representations, so repeated calculations can produce small representation errors. Accept either:
- Store whole kobo as integer: N1.25 → 125 kobo; calculate in kobo and format naira/kobo for display; or
- Use decimal arithmetic (`Decimal` constructed from strings) with an explicit rounding/quantization policy.

Evidence of a useful experiment: compare `0.1 + 0.2` with `0.3` and explain why the displayed/stored values can differ slightly. Good proposed tests include exact whole-kobo outcomes, percentage values requiring half-kobo rounding, and values just below/at/above a rounding boundary. The learner should name the rounding rule and not assert one universal policy without checking business/accounting requirements. Credit trustworthy research or a clearly explained experiment, not only copied terminology.

## G. Real-world extension: acceptable requirement examples

There is no single required feature. A good response names a user, a behavior, relevant data, and an observable expected result. Examples:
- **Returns:** “When a cashier records a returned item, the report shows the sale and return separately and reduces net sales by the returned amount; it does not silently erase the original sale.”
- **Expenses/profit:** “At closing, the owner enters today’s expenses and purchase cost; the report distinguishes gross sales, expenses and the defined profit estimate.”
- **Persistence:** “When the program closes and reopens, yesterday’s dated sales remain available.”
- **Stock:** “After a sale, recorded stock decreases by sold quantity; the program warns rather than allowing a sale above available stock.”
- **Credit:** “The report distinguishes cash received from sales made on credit.”

Student need not build the feature. A precise, testable requirement is the aim. Avoid accepting “add a database” as a requirement; it names a technology, not user behavior.

## H. Knowledge-check answer key

| Question | Expected response / evidence |
|---|---|
| What does `input()` return? | A string (`str`) containing typed text. |
| Why convert it? | Arithmetic requires numeric data; conversion changes representation, while validation must also handle conversion failure and business constraints. |
| What is a parameter? | A named input in a function definition, such as `price` in `def line_total(price, quantity)`. A supplied value such as 200 at call time is an argument. |
| What does `return` do? | Sends a result to the caller and exits that function call; it is not the same as printing. |
| Why test the exact threshold? | To establish whether the comparison matches policy at equality and catch `>`/`>=` mistakes. |
| What can a sales total tell us? | Value of modeled sales for the recorded items and rules. It cannot alone tell profit, cash collected, stock remaining, or completeness/accuracy of records. |
| Predict a changed output, run and explain. | There is intentionally no single number: assess whether the learner identifies the changed input and affected line/branch, predicts before running, checks with arithmetic, then explains discrepancies. For the provided demo, changing 500 × 12 to 500 × 8 changes subtotal from N6,000 to N4,000; discount changes from N600 to zero and final changes from N5,400 to N4,000. |

## I. Reflection, homework, and next-class expectations

Reflection prompts have no fixed “correct” personal answer. A credible response identifies the learner’s actual degree of independence, specific hint/support used, a concrete error or uncertainty, a debugging action and what evidence confirmed a fix. “I understand everything” without demonstration is not evidence. A learner with no errors may describe a prediction/test and a limitation they noticed instead.

Homework is complete when it includes: a plan/pseudocode; runnable program; expected results for at least three relevant cases (below/at/above if discount is implemented); a student-authored explanation; and truthful I/G/AI contribution labels. A solution that runs but has no explanation or tests is incomplete evidence. Next class readiness is shown by explaining the line calculation and changing a product or quantity with a correct prediction; otherwise begin with a short retrieval activity rather than moving ahead automatically.

## J. Response signals: on track, needs prompting, or reteach

| Signal | What it looks like |
|---|---|
| On track | Student names the real inputs and scope, computes N9,400 for initial example, distinguishes revenue from profit, predicts a branch at threshold, explains input conversion and function return, and checks their own output. They can make a small change and test it. |
| Needs prompting | Correct idea appears after a problem/concept hint; learner may mix up input text or `return`/`print`, or omit a boundary test. Record G and practise one more small example. |
| Reteach / prerequisite check | Student cannot explain what is multiplied/added, treats product names as numeric quantities, says sales equals profit despite discussion, cannot trace the branch or function after modeling, or accepts nonsensical/negative inputs without considering rules. Reduce scope, return to paper examples, and reassess later. |

Do not penalize a different correct design, spelling, formatting, or communication style. Evaluate whether the student’s assumptions are stated, the solution matches the chosen requirement, and the reasoning can be demonstrated.
