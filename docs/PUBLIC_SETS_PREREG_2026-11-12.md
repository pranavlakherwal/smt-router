<!-- Copied on 12 November 2026 from personal-twin reports/routing_reliability/PUBLIC_SETS_2_PREREG_2026-11-12.md, committed there
before the first paid call (d0a01bf) and with addendum 1 (b25cbff). Paths named inside refer to that private repository. -->

# Pre-registration: four public task sets with real keys

Written 12 November 2026, before the first paid call of this study. Committed and pushed before any spend.

## Why

The router's public table of 5 and 6 November covers maths, an exam, reasoning and claims on four public sets. Our own typed prompts (10 and 11 November) cannot be graded against a key, only against a reference, and under the trusted judge no setting cleared any bar. Pranav, 12 November: measure instruction following, reasoning and SimpleQA first, add HumanEval, come back to deeper coding later; keep an internal table at every bar from 20 to 95 and focus the paper on the top bars.

## The sets and their keys

| Kind | Public set | Key | Drawn |
|---|---|---|---|
| instruction following | IFEval (Google, 541 prompts) | the official checkers: strict, every instruction followed | 100 first, 100 fresh |
| reasoning | BBH (Big-Bench Hard, 27 tasks) | the target string, exact match after normalisation, stratified across tasks | 100 first, 100 fresh |
| facts | SimpleQA (OpenAI, 4,326 questions) | the gold answer, with the official grading template read by a grader model (correct, incorrect, not attempted) | 100 first, 100 fresh |
| coding | HumanEval+ (EvalPlus, 164 problems) | the extended tests, run in a Docker sandbox with no network | 100 first, 64 fresh |

Seed 20261112. The checkers are proven before any paid call: each on a fabricated right and wrong answer, and HumanEval on its 164 canonical solutions, which must all pass.

## The rule

Settings: the measured table's entries, cheapest first by the sum of measured dollars per task; `openrouter/auto` excluded. Screen on the first 100 in groups of eight until the kind's cap. Internal ladder: at every bar 20, 30, 40, 50, 60, 70, 80, 90, 95 the table names how many settings hit it on the first 100 and the cheapest one. Paper bars: 80, 90, 95. Fresh: the three cheapest settings per paper bar that hit it, on the fresh 100. An option is the cheapest setting that hit a paper bar on the first 100 and held it on the fresh 100. Wilson intervals on the pooled halves.

The SimpleQA grader is gpt-6-luna, never grading its own answers (gemma-4-31b stands in); not attempted counts as wrong, the way the public score does. HumanEval replies are run in a sandbox; a reply that does not pass the extended tests is wrong.

Standard Compute receives the same four public sets on its named models at flat rate, graded the same way, in a separate table beside the OpenRouter one; its rows never enter the live table.

## Budget and stops

OpenRouter, by kind, on the kind's own meter: instruction following $1.50, reasoning $1.50, SimpleQA $1.50 plus $0.30 for its grader, HumanEval $2.20. $7.00 in all. Every request carries `provider: {"data_collection": "deny"}`. Receipts per stage with calls, errors, stored spend and OpenRouter's counter before and after. Nothing unspent is spent elsewhere. No Claude API call in this study.

## What counts as a result

The ladder table per kind, whatever it shows. Options at 80, 90 and 95 where cleared twice; "none cleared" is a result. The share of settings that answer empty or cut at the token cap, per kind. The Standard Compute table beside the OpenRouter one.

## What we will not claim

Anything about prompts outside these sets. Anything about coding beyond HumanEval's function-level problems. Anything about a setting the cap left unmeasured. Any bar below 80 as an option; the lower bars are internal reading only.

---
Addenda

### Addendum 1, 12 November, after the OpenRouter screens and before any further spend

**The BBH checker.** A reply with no "Answer:" line came back as unmeasured, and the ladder dropped any setting with one such reply among its 100. 34 of 61 settings vanished that way: deepseek-v4-flash with one unparsed reply, llama-3.2-1b with 62. Under the key above, exact match, such a reply is wrong. The checker now scores it 0 and marks it. The 231 stored rows were scored again from their kept text, with no new call and no row rewritten. Table 3 counts these replies per setting. The BBH fresh half then runs as written, under the BBH cap.

**Money moved. The $7.00 total stands.** Two estimates were off. The IFEval screen used $1.49 of its $1.50 before the fresh half, which got one cell per setting. The SimpleQA grader's $0.30 read 1,822 of 6,100 first-half answers: 15 of 61 settings, the cheapest ones. "Nothing unspent is spent elsewhere" was written to stop new work. Here the unspent money finishes measurements already paid for. New caps: IFEval $1.70 (was $1.50), BBH $1.50, SimpleQA answers $1.15 (was $1.50, spent $1.15, so no SimpleQA fresh half), the grader $1.35 (was $0.30), HumanEval $1.30 (was $2.20, spent $1.29). The sum is $7.00. Grading order: the OpenRouter first half, then Standard Compute's twelve. What the grader cap leaves ungraded stays ungraded and is named as such.
