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
