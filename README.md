# Problem-First Software Engineering Curriculum

A practical, project-based learning pack for teaching software engineering through problems before technology. The first lesson is developed around a Nigerian provision store’s daily sales calculation.

## Deliverables

- `pdfs/A_Student_Curriculum_Guide.pdf` — learning journey, six phases, projects, milestones and assessment approach.
- `pdfs/B_Individual_Lesson_Handout.pdf` — student-facing first lesson with progressive discovery, Python examples, guided practice and unsolved independent challenges.
- `pdfs/C_Instructor_Lesson_Guide.pdf` — facilitation notes, progressive hints, a comprehensive answer key for the student prompts and exercises, worked examples, test matrix and assessment record.
- `pdfs/D_Student_Progress_Evidence_Report.pdf` — rubric, evidence tracker, portfolio checklist and parent/guardian template.

Editable source content is in `docs/`; reproducible PDF generation is in `src/render_pdfs.py`. Lesson examples are in `examples/lesson01/`. A sequenced library of practice projects and separate expected-output checks is in `micro_projects/`.

## Build PDFs

Python 3.10+ and ReportLab are required. The PDFs use DejaVu Sans fonts available on common Linux distributions.

```bash
python -m pip install -r requirements.txt
python src/render_pdfs.py
```

## Run lesson examples

```bash
python examples/lesson01/stage1_one_product.py
python examples/lesson01/stage2_multiple_products.py
python examples/lesson01/stage3_input_output.py
python examples/lesson01/stage4_conditional_discount.py
python examples/lesson01/stage5_functions.py
python examples/lesson01/stage6_complete_shop.py
```

The interactive examples expect keyboard input. Run the rule tests with `python -m unittest discover -s tests`. The discount example is a teaching rule, not accounting guidance. The complete mini-program is a prototype; it does not persist data or cover returns, credit, tax, inventory, auditing, or robust decimal money handling. The staged progression is intentional: do not introduce all concepts before the learner sees the need.

## Teaching and evidence principles

Use **Problem → Thinking → Design → Concept → Implementation → Testing → Reflection**. The student should reason and implement most of the work. Do not provide solutions to independent challenges before an attempt. Record support transparently as independent, guided, or materially AI-assisted, and verify understanding through explanation and transfer—not attendance or completion alone.
