# Lesson design

How each station of a lesson path is designed and written. The field names and limits
are enforced by `scripts/build_page.py`; this file says what good content is.

## The five patterns

Each station applies one or two patterns. Keep the pattern's rule when writing.

| Station | Pattern | Rule |
| :--- | :--- | :--- |
| Station 1 | Learning-curve breaker | Only what the learner can use at once. Name what to learn first, what to skip entirely, and the one exercise that, done once, puts the learner ahead of months of passive reading. |
| Level 1 | Real-mistake simulation | Drop the learner into a situation where they will likely get it wrong. On a wrong answer, give no answer: ask one question that makes them find the flaw in their own reasoning. The answer opens only after two attempts. |
| Level 1 hint | Hard-content translation | First the one sentence that, once understood, makes the rest clear; then an everyday comparison with no technical terms. |
| Level 2 | Hidden-gap detector | Questions that look simple but expose a learner who has not gone deep. Every wrong answer says which foundation is missing. |
| 7-day plan | Personal path architect | From the learner's real goal, time and prior knowledge: each day one 45-minute task, a clear criterion to know it is done right, and one thing not to do that day. If the plan does not reach the goal, redo it. |

## The six lenses (Level 1)

Systems thinking reads the source as a system before its details. Write one to three
questions per lens, in this order:

| `lens` | Name on the page | The question the lens asks |
| :--- | :--- | :--- |
| `purpose` | Mục đích | Why does this system exist, and what breaks without it? |
| `boundary` | Ranh giới | What is inside it, what is outside, and who owns what? |
| `parts` | Thành phần | What are its main parts, and where does each kind of thing belong? |
| `flow` | Kết nối và luồng | How do data, control or work move between the parts, in what order? |
| `feedback` | Vòng phản hồi và trạng thái | What accumulates over time, and what loops correct or reinforce it? |
| `leverage` | Điểm đòn bẩy | Where does a small change have a large effect? |

## Writing Level 1 questions

- `scenario`: a concrete situation a beginner meets, phrased so the naive answer is
  wrong. A colleague's wrong claim, a request with a hidden trap, or a symptom to
  explain all work.
- `question`: open, answerable in two to five sentences in the learner's own words.
- `points`: two to four key points, one claim each, taken from the source and cited
  as `path:line`, `path:start-end` or a URL. Claude grades against these and keeps
  them hidden until the answer opens; a point the source does not state is a bug.
- `keyline`: the one sentence of the source that unlocks this lens.
- `analogy`: an everyday comparison (a hospital, a kitchen, a shift handover); no
  technical terms.
- `fallback`: the Socratic question shown when Claude is not available; it points at
  the flaw without stating the answer.

## Writing Level 2 questions

- Five questions, each one sentence that looks easy.
- Four options; one is right and cited in `src`.
- Each wrong option is a real beginner misconception, and its gap text names the
  missing foundation: "Bạn chưa biết …", "Bạn đang nhầm … với …".
- When Level 1 answers show a misconception, a later rebuild may turn it into a
  wrong option.

## Writing Station 1 and the plan

- `learn_first`: two to five items, in learning order, each usable right away.
- `skip`: the parts a beginner can ignore entirely, named by path or topic.
- `exercise`: one task done once, with a way to check the result against the source.
- `plan.context`: the parts of the source the generated plan may use, in one line.
- `plan.goal`, `time`, `known`: realistic defaults the learner can edit.
- `plan.sample`: seven days that follow the pattern rule; the page marks it as an
  example until the learner generates their own.

## Language

Short, plain Vietnamese sentences. Keep the source's terms in English and explain each
the first time it appears. Address the learner as "bạn".
