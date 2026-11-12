<!-- Copied on 12 November 2026 from the private measurement harness (personal-twin, agents/router/experiments/public_sets_2_run.py).
In this repository the table is data/public_sets_2026-11-12_table.json, the per-task right or wrong matrix (OpenRouter rows) is
data/public_sets_2026-11-12_outcomes.json, and tests/test_public_sets_data.py recounts the matrix to the table. Table 5 (Standard Compute,
flat rate) ends where that plan's credit ran out on 12 November at 22:25: IFEval on 29 models, BBH on 25, nothing on SimpleQA or HumanEval. -->

# Four public task sets with real keys, run 2026-11-12

5 of 12 options are named below, each the cheapest setting that cleared a paper bar twice on a public key.

Written 12 Nov 2026 from stored rows by `agents/router/experiments/public_sets_2_run.py tables`. The plan came first: `reports/routing_reliability/PUBLIC_SETS_2_PREREG_2026-11-12.md`.

## What each key is

- Instruction following (IFEval): the official checkers, strict. Every instruction in the prompt must be followed.
- Reasoning (BBH): the target string, an exact match once spacing and case are cleaned up. A reply with no Answer line is wrong, and Table 3 counts them.
- Facts (SimpleQA): the gold answer, read by the grader openai/gpt-6-luna with the official template. When the setting under test is a gpt-6-luna model, the grader is google/gemma-4-31b-it. Not attempted counts as wrong.
- Coding (HumanEval): the extended tests, run in a Docker sandbox with no network. A reply that fails a test is wrong.

A setting hits a bar when its right answers out of n reach the bar on the first half. It holds the bar when it does so again on the fresh half.

## Table 1: options at 80, 90 and 95 per kind

| Kind of job | Bar | Settings that hit it | Cheapest that held it | First half | Fresh half | Both, 95% range | $ per 1,000 answers |
|---|---|---|---|---|---|---|---|
| Instruction following (IFEval) | 80 | 23 | amazon/nova-micro-v1 | 80 of 100 | 82 of 100 | 75 to 86 | 0.052 |
| Instruction following (IFEval) | 90 | 3 | meta-llama/llama-3.3-70b-instruct | 90 of 100 | 91 of 100 | 86 to 94 | 0.290 |
| Instruction following (IFEval) | 95 | 0 | none reached it | | | | |
| Reasoning (BBH) | 80 | 10 | google/gemma-4-26b-a4b-it | 83 of 100 | 83 of 100 | 77 to 88 | 0.054 |
| Reasoning (BBH) | 90 | 0 | none reached it | | | | |
| Reasoning (BBH) | 95 | 0 | none reached it | | | | |
| Facts (SimpleQA) | 80 | 0 | none reached it | | | | |
| Facts (SimpleQA) | 90 | 0 | none reached it | | | | |
| Facts (SimpleQA) | 95 | 0 | none reached it | | | | |
| Coding (HumanEval) | 80 | 37 | qwen/qwen3.7-flash@think-off | 88 of 100 | 59 of 64 | 84 to 93 | 0.039 |
| Coding (HumanEval) | 90 | 14 | google/gemma-4-26b-a4b-it | 95 of 100 | 60 of 64 | 90 to 97 | 0.046 |
| Coding (HumanEval) | 95 | 1 | none held it on the fresh half | | | | |

## Table 2: the full ladder from 20 to 95 per kind

Internal reading only. Counts are on the first half. No bar below 80 is an option.

| Kind of job | Bar | Settings that hit it | Cheapest that hit it | Its $ per 1,000 answers |
|---|---|---|---|---|
| Instruction following (IFEval) | 20 | 52 | mistralai/mistral-nemo | 0.014 |
| Instruction following (IFEval) | 30 | 52 | mistralai/mistral-nemo | 0.014 |
| Instruction following (IFEval) | 40 | 51 | mistralai/mistral-nemo | 0.014 |
| Instruction following (IFEval) | 50 | 51 | mistralai/mistral-nemo | 0.014 |
| Instruction following (IFEval) | 60 | 46 | inclusionai/ling-3.0-tiny@think-off | 0.029 |
| Instruction following (IFEval) | 70 | 41 | inclusionai/ling-3.0-tiny@think-off | 0.029 |
| Instruction following (IFEval) | 80 | 23 | amazon/nova-micro-v1 | 0.052 |
| Instruction following (IFEval) | 90 | 3 | deepseek/deepseek-v3.2 | 0.177 |
| Instruction following (IFEval) | 95 | 0 | none |  |
| Reasoning (BBH) | 20 | 59 | meta-llama/llama-3.1-8b-instruct | 0.012 |
| Reasoning (BBH) | 30 | 55 | meta-llama/llama-3.1-8b-instruct | 0.012 |
| Reasoning (BBH) | 40 | 50 | meta-llama/llama-3.1-8b-instruct | 0.012 |
| Reasoning (BBH) | 50 | 40 | meta-llama/llama-3.1-8b-instruct | 0.012 |
| Reasoning (BBH) | 60 | 32 | nvidia/nemotron-3-nano-30b-a3b@think-off | 0.021 |
| Reasoning (BBH) | 70 | 22 | google/gemma-4-26b-a4b-it | 0.054 |
| Reasoning (BBH) | 80 | 10 | google/gemma-4-26b-a4b-it | 0.054 |
| Reasoning (BBH) | 90 | 0 | none |  |
| Reasoning (BBH) | 95 | 0 | none |  |
| Facts (SimpleQA) | 20 | 8 | deepseek/deepseek-v4-flash | 0.018 |
| Facts (SimpleQA) | 30 | 5 | nex-agi/nex-n2.5-pro | 0.247 |
| Facts (SimpleQA) | 40 | 3 | nex-agi/nex-n2.5-pro | 0.247 |
| Facts (SimpleQA) | 50 | 2 | nex-agi/nex-n2.5-pro | 0.247 |
| Facts (SimpleQA) | 60 | 1 | google/gemini-3.7-flash | 1.191 |
| Facts (SimpleQA) | 70 | 0 | none |  |
| Facts (SimpleQA) | 80 | 0 | none |  |
| Facts (SimpleQA) | 90 | 0 | none |  |
| Facts (SimpleQA) | 95 | 0 | none |  |
| Coding (HumanEval) | 20 | 60 | mistralai/mistral-nemo | 0.005 |
| Coding (HumanEval) | 30 | 59 | mistralai/mistral-nemo | 0.005 |
| Coding (HumanEval) | 40 | 59 | mistralai/mistral-nemo | 0.005 |
| Coding (HumanEval) | 50 | 59 | mistralai/mistral-nemo | 0.005 |
| Coding (HumanEval) | 60 | 57 | inclusionai/ling-3.0-tiny@think-off | 0.012 |
| Coding (HumanEval) | 70 | 52 | inclusionai/ling-3.0-tiny@think-off | 0.012 |
| Coding (HumanEval) | 80 | 37 | qwen/qwen3.7-flash@think-off | 0.039 |
| Coding (HumanEval) | 90 | 14 | google/gemma-4-26b-a4b-it | 0.046 |
| Coding (HumanEval) | 95 | 1 | google/gemma-4-26b-a4b-it | 0.046 |

## Table 3: every setting on the first half

| Setting | Kind of job | Right | n | $ per 1,000 answers | Empty | Cut | No answer line | Bars hit |
|---|---|---|---|---|---|---|---|---|
| mistralai/mistral-nemo | Instruction following (IFEval) | 58 | 100 | 0.014 | 0 | 2 | 0 | 20, 30, 40, 50 |
| mistralai/mistral-nemo | Reasoning (BBH) | 14 | 100 | 0.006 | 0 | 0 | 0 | none |
| mistralai/mistral-nemo | Facts (SimpleQA) | 5 | 100 | 0.001 | 0 | 0 | 0 | none |
| mistralai/mistral-nemo | Coding (HumanEval) | 50 | 100 | 0.005 | 0 | 0 | 0 | 20, 30, 40, 50 |
| meta-llama/llama-3.1-8b-instruct | Instruction following (IFEval) | 71 | 100 | 0.035 | 0 | 2 | 0 | 20, 30, 40, 50, 60, 70 |
| meta-llama/llama-3.1-8b-instruct | Reasoning (BBH) | 50 | 100 | 0.012 | 0 | 3 | 5 | 20, 30, 40, 50 |
| meta-llama/llama-3.1-8b-instruct | Facts (SimpleQA) | 0 | 100 | 0.002 | 0 | 0 | 0 | none |
| meta-llama/llama-3.1-8b-instruct | Coding (HumanEval) | 52 | 100 | 0.011 | 0 | 0 | 0 | 20, 30, 40, 50 |
| qwen/qwen3.7-flash@think-off | Instruction following (IFEval) | 78 | 100 | 0.045 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| qwen/qwen3.7-flash@think-off | Reasoning (BBH) | 88 | 100 | 0.060 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| qwen/qwen3.7-flash@think-off | Facts (SimpleQA) | 10 | 100 | 0.003 | 0 | 0 | 0 | none |
| qwen/qwen3.7-flash@think-off | Coding (HumanEval) | 88 | 100 | 0.039 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-3-4b-it | Instruction following (IFEval) | 74 | 100 | 0.060 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| google/gemma-3-4b-it | Reasoning (BBH) | 65 | 100 | 0.024 | 1 | 0 | 1 | 20, 30, 40, 50, 60 |
| google/gemma-3-4b-it | Facts (SimpleQA) | 2 | 100 | 0.003 | 0 | 0 | 0 | none |
| google/gemma-3-4b-it | Coding (HumanEval) | 61 | 100 | 0.032 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| inclusionai/ling-3.0-tiny@think-off | Instruction following (IFEval) | 70 | 100 | 0.029 | 0 | 8 | 0 | 20, 30, 40, 50, 60, 70 |
| inclusionai/ling-3.0-tiny@think-off | Reasoning (BBH) | 37 | 100 | 0.020 | 0 | 0 | 0 | 20, 30 |
| inclusionai/ling-3.0-tiny@think-off | Facts (SimpleQA) | 3 | 100 | 0.004 | 0 | 1 | 0 | none |
| inclusionai/ling-3.0-tiny@think-off | Coding (HumanEval) | 76 | 100 | 0.012 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| mistralai/mistral-small-24b-instruct-2501 | Instruction following (IFEval) | 77 | 100 | 0.040 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| mistralai/mistral-small-24b-instruct-2501 | Reasoning (BBH) | 24 | 100 | 0.030 | 0 | 0 | 1 | 20 |
| mistralai/mistral-small-24b-instruct-2501 | Facts (SimpleQA) | 2 | 100 | 0.004 | 0 | 0 | 0 | none |
| mistralai/mistral-small-24b-instruct-2501 | Coding (HumanEval) | 77 | 100 | 0.024 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| google/gemma-3-12b-it | Instruction following (IFEval) | 73 | 100 | 0.105 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| google/gemma-3-12b-it | Reasoning (BBH) | 67 | 100 | 0.037 | 1 | 0 | 1 | 20, 30, 40, 50, 60 |
| google/gemma-3-12b-it | Facts (SimpleQA) | 5 | 100 | 0.006 | 0 | 0 | 0 | none |
| google/gemma-3-12b-it | Coding (HumanEval) | 73 | 100 | 0.047 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| meta-llama/llama-3.2-1b-instruct | Instruction following (IFEval) | 36 | 100 | 0.135 | 0 | 0 | 0 | 20, 30 |
| meta-llama/llama-3.2-1b-instruct | Reasoning (BBH) | 6 | 100 | 0.087 | 0 | 0 | 62 | none |
| meta-llama/llama-3.2-1b-instruct | Facts (SimpleQA) | 2 | 100 | 0.007 | 0 | 0 | 0 | none |
| meta-llama/llama-3.2-1b-instruct | Coding (HumanEval) | 25 | 100 | 0.017 | 0 | 0 | 0 | 20 |
| z-ai/glm-4.7-flash@think-off | Instruction following (IFEval) | 76 | 100 | 0.260 | 0 | 6 | 0 | 20, 30, 40, 50, 60, 70 |
| z-ai/glm-4.7-flash@think-off | Reasoning (BBH) | 41 | 100 | 0.102 | 0 | 1 | 1 | 20, 30, 40 |
| z-ai/glm-4.7-flash@think-off | Facts (SimpleQA) | 4 | 100 | 0.007 | 0 | 0 | 0 | none |
| z-ai/glm-4.7-flash@think-off | Coding (HumanEval) | 80 | 100 | 0.089 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| mistralai/mistral-small-3.2-24b-instruct | Instruction following (IFEval) | 78 | 100 | 0.106 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| mistralai/mistral-small-3.2-24b-instruct | Reasoning (BBH) | 51 | 100 | 0.083 | 0 | 0 | 0 | 20, 30, 40, 50 |
| mistralai/mistral-small-3.2-24b-instruct | Facts (SimpleQA) | 7 | 100 | 0.007 | 0 | 0 | 0 | none |
| mistralai/mistral-small-3.2-24b-instruct | Coding (HumanEval) | 83 | 100 | 0.046 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| amazon/nova-lite-v1 | Instruction following (IFEval) | 84 | 100 | 0.090 | 0 | 2 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| amazon/nova-lite-v1 | Reasoning (BBH) | 47 | 100 | 0.045 | 0 | 1 | 1 | 20, 30, 40 |
| amazon/nova-lite-v1 | Facts (SimpleQA) | 3 | 100 | 0.007 | 0 | 0 | 0 | none |
| amazon/nova-lite-v1 | Coding (HumanEval) | 77 | 100 | 0.041 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| mistralai/ministral-3b-2512 | Instruction following (IFEval) | 50 | 100 | 0.071 | 0 | 1 | 0 | 20, 30, 40, 50 |
| mistralai/ministral-3b-2512 | Reasoning (BBH) | 47 | 100 | 0.040 | 0 | 1 | 2 | 20, 30, 40 |
| mistralai/ministral-3b-2512 | Facts (SimpleQA) | 3 | 100 | 0.007 | 0 | 0 | 0 | none |
| mistralai/ministral-3b-2512 | Coding (HumanEval) | 64 | 100 | 0.025 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| microsoft/phi-4 | Instruction following (IFEval) | 65 | 100 | 0.066 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| microsoft/phi-4 | Reasoning (BBH) | 23 | 100 | 0.040 | 0 | 0 | 0 | 20 |
| microsoft/phi-4 | Facts (SimpleQA) | 6 | 100 | 0.008 | 0 | 0 | 0 | none |
| microsoft/phi-4 | Coding (HumanEval) | 79 | 100 | 0.025 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| amazon/nova-micro-v1 | Instruction following (IFEval) | 80 | 100 | 0.052 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| amazon/nova-micro-v1 | Reasoning (BBH) | 48 | 100 | 0.033 | 0 | 0 | 0 | 20, 30, 40 |
| amazon/nova-micro-v1 | Facts (SimpleQA) | 3 | 100 | 0.008 | 0 | 0 | 0 | none |
| amazon/nova-micro-v1 | Coding (HumanEval) | 69 | 100 | 0.021 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| nvidia/nemotron-3.5-lightning@think-off | Instruction following (IFEval) | 68 | 100 | 0.090 | 0 | 1 | 0 | 20, 30, 40, 50, 60 |
| nvidia/nemotron-3.5-lightning@think-off | Reasoning (BBH) | 33 | 100 | 0.062 | 0 | 1 | 2 | 20, 30 |
| nvidia/nemotron-3.5-lightning@think-off | Facts (SimpleQA) | 5 | 100 | 0.010 | 0 | 0 | 0 | none |
| nvidia/nemotron-3.5-lightning@think-off | Coding (HumanEval) | 83 | 100 | 0.049 | 0 | 2 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-3-27b-it | Instruction following (IFEval) | 79 | 100 | 0.207 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| google/gemma-3-27b-it | Reasoning (BBH) | 62 | 100 | 0.065 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| google/gemma-3-27b-it | Facts (SimpleQA) | 8 | 100 | 0.010 | 0 | 0 | 0 | none |
| google/gemma-3-27b-it | Coding (HumanEval) | 74 | 100 | 0.093 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| mistralai/ministral-8b-2512 | Instruction following (IFEval) | 58 | 100 | 0.117 | 0 | 0 | 0 | 20, 30, 40, 50 |
| mistralai/ministral-8b-2512 | Reasoning (BBH) | 48 | 100 | 0.046 | 0 | 0 | 0 | 20, 30, 40 |
| mistralai/ministral-8b-2512 | Facts (SimpleQA) | 3 | 100 | 0.011 | 0 | 0 | 0 | none |
| mistralai/ministral-8b-2512 | Coding (HumanEval) | 75 | 100 | 0.041 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| google/gemini-2.5-flash-lite | Instruction following (IFEval) | 84 | 100 | 0.192 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemini-2.5-flash-lite | Reasoning (BBH) | 74 | 100 | 0.140 | 0 | 0 | 4 | 20, 30, 40, 50, 60, 70 |
| google/gemini-2.5-flash-lite | Facts (SimpleQA) | 10 | 100 | 0.013 | 0 | 0 | 0 | none |
| google/gemini-2.5-flash-lite | Coding (HumanEval) | 80 | 100 | 0.142 | 0 | 2 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-4-26b-a4b-it | Instruction following (IFEval) | 86 | 100 | 0.054 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-4-26b-a4b-it | Reasoning (BBH) | 83 | 100 | 0.054 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-4-26b-a4b-it | Facts (SimpleQA) | 4 | 100 | 0.013 | 0 | 0 | 0 | none |
| google/gemma-4-26b-a4b-it | Coding (HumanEval) | 95 | 100 | 0.046 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90, 95 |
| mistralai/mistral-small-2603 | Instruction following (IFEval) | 79 | 100 | 0.319 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| mistralai/mistral-small-2603 | Reasoning (BBH) | 62 | 100 | 0.180 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| mistralai/mistral-small-2603 | Facts (SimpleQA) | 6 | 100 | 0.013 | 0 | 0 | 0 | none |
| mistralai/mistral-small-2603 | Coding (HumanEval) | 84 | 100 | 0.105 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-4.1-nano | Instruction following (IFEval) | 72 | 100 | 0.118 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| openai/gpt-4.1-nano | Reasoning (BBH) | 28 | 100 | 0.089 | 0 | 0 | 1 | 20 |
| openai/gpt-4.1-nano | Facts (SimpleQA) | 9 | 100 | 0.013 | 0 | 0 | 0 | none |
| openai/gpt-4.1-nano | Coding (HumanEval) | 84 | 100 | 0.066 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| mistralai/ministral-14b-2512 | Instruction following (IFEval) | 63 | 100 | 0.161 | 0 | 1 | 0 | 20, 30, 40, 50, 60 |
| mistralai/ministral-14b-2512 | Reasoning (BBH) | 41 | 100 | 0.074 | 0 | 1 | 1 | 20, 30, 40 |
| mistralai/ministral-14b-2512 | Facts (SimpleQA) | 3 | 100 | 0.014 | 0 | 0 | 0 | none |
| mistralai/ministral-14b-2512 | Coding (HumanEval) | 77 | 100 | 0.053 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| qwen/qwen3-30b-a3b-instruct-2507 | Instruction following (IFEval) | 82 | 100 | 0.138 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| qwen/qwen3-30b-a3b-instruct-2507 | Reasoning (BBH) | 48 | 100 | 0.132 | 0 | 1 | 4 | 20, 30, 40 |
| qwen/qwen3-30b-a3b-instruct-2507 | Facts (SimpleQA) | 17 | 100 | 0.016 | 0 | 0 | 0 | none |
| qwen/qwen3-30b-a3b-instruct-2507 | Coding (HumanEval) | 80 | 100 | 0.053 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| deepseek/deepseek-v4-flash | Instruction following (IFEval) | 83 | 100 | 0.109 | 1 | 1 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| deepseek/deepseek-v4-flash | Reasoning (BBH) | 53 | 100 | 0.055 | 1 | 1 | 1 | 20, 30, 40, 50 |
| deepseek/deepseek-v4-flash | Facts (SimpleQA) | 22 | 100 | 0.018 | 0 | 0 | 0 | 20 |
| deepseek/deepseek-v4-flash | Coding (HumanEval) | 82 | 100 | 0.072 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| meta-llama/llama-4-scout | Instruction following (IFEval) | 84 | 100 | 0.131 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| meta-llama/llama-4-scout | Reasoning (BBH) | 75 | 100 | 0.111 | 0 | 0 | 1 | 20, 30, 40, 50, 60, 70 |
| meta-llama/llama-4-scout | Facts (SimpleQA) | 5 | 100 | 0.019 | 0 | 0 | 0 | none |
| meta-llama/llama-4-scout | Coding (HumanEval) | 72 | 100 | 0.065 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| nvidia/nemotron-3-nano-30b-a3b@think-off | Instruction following (IFEval) | 79 | 100 | 0.140 | 0 | 6 | 0 | 20, 30, 40, 50, 60, 70 |
| nvidia/nemotron-3-nano-30b-a3b@think-off | Reasoning (BBH) | 63 | 100 | 0.021 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| nvidia/nemotron-3-nano-30b-a3b@think-off | Facts (SimpleQA) | 3 | 100 | 0.025 | 0 | 1 | 0 | none |
| nvidia/nemotron-3-nano-30b-a3b@think-off | Coding (HumanEval) | 72 | 100 | 0.042 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| upstage/solar-mini4 | Instruction following (IFEval) | 75 | 100 | 0.078 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| upstage/solar-mini4 | Reasoning (BBH) | 24 | 100 | 0.060 | 0 | 3 | 1 | 20 |
| upstage/solar-mini4 | Facts (SimpleQA) | 5 | 100 | 0.022 | 0 | 1 | 0 | none |
| upstage/solar-mini4 | Coding (HumanEval) | 81 | 100 | 0.041 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| prism-ml/ternary-bonsai-2-9b@think-off | Instruction following (IFEval) | 80 | 100 | 0.059 | 0 | 3 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| prism-ml/ternary-bonsai-2-9b@think-off | Reasoning (BBH) | 77 | 100 | 0.075 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| prism-ml/ternary-bonsai-2-9b@think-off | Facts (SimpleQA) | 2 | 100 | 0.022 | 0 | 2 | 0 | none |
| prism-ml/ternary-bonsai-2-9b@think-off | Coding (HumanEval) | 78 | 100 | 0.048 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| ibm-granite/granite-4.2-8b@think-off | Instruction following (IFEval) | 80 | 100 | 0.133 | 0 | 4 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| ibm-granite/granite-4.2-8b@think-off | Reasoning (BBH) | 70 | 100 | 0.269 | 0 | 15 | 10 | 20, 30, 40, 50, 60, 70 |
| ibm-granite/granite-4.2-8b@think-off | Facts (SimpleQA) | 2 | 100 | 0.023 | 0 | 0 | 0 | none |
| ibm-granite/granite-4.2-8b@think-off | Coding (HumanEval) | 76 | 100 | 0.146 | 0 | 10 | 0 | 20, 30, 40, 50, 60, 70 |
| google/gemma-4-31b-it | Instruction following (IFEval) | 88 | 100 | 0.104 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-4-31b-it | Reasoning (BBH) | 85 | 100 | 0.106 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemma-4-31b-it | Facts (SimpleQA) | 5 | 100 | 0.037 | 0 | 1 | 0 | none |
| google/gemma-4-31b-it | Coding (HumanEval) | 94 | 100 | 0.099 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| upstage/solar-pro4 | Instruction following (IFEval) | 85 | 100 | 0.279 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| upstage/solar-pro4 | Reasoning (BBH) | 83 | 100 | 0.172 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| upstage/solar-pro4 | Facts (SimpleQA) | 12 | 100 | 0.039 | 0 | 0 | 0 | none |
| upstage/solar-pro4 | Coding (HumanEval) | 87 | 100 | 0.161 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| bytedance-seed/seed-2.0-mini@think-off | Instruction following (IFEval) | 83 | 100 | 0.201 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| bytedance-seed/seed-2.0-mini@think-off | Reasoning (BBH) | 74 | 100 | 0.159 | 0 | 1 | 1 | 20, 30, 40, 50, 60, 70 |
| bytedance-seed/seed-2.0-mini@think-off | Facts (SimpleQA) | 14 | 100 | 0.042 | 0 | 0 | 0 | none |
| bytedance-seed/seed-2.0-mini@think-off | Coding (HumanEval) | 87 | 100 | 0.067 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-4o-mini | Instruction following (IFEval) | 81 | 100 | 0.210 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-4o-mini | Reasoning (BBH) | 56 | 100 | 0.116 | 0 | 0 | 0 | 20, 30, 40, 50 |
| openai/gpt-4o-mini | Facts (SimpleQA) | 6 | 100 | 0.044 | 0 | 1 | 0 | none |
| openai/gpt-4o-mini | Coding (HumanEval) | 85 | 100 | 0.097 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| nex-agi/nex-n2.5-mini | Instruction following (IFEval) | 84 | 100 | 0.115 | 3 | 5 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| nex-agi/nex-n2.5-mini | Reasoning (BBH) | 49 | 100 | 0.045 | 3 | 3 | 3 | 20, 30, 40 |
| nex-agi/nex-n2.5-mini | Facts (SimpleQA) | 12 | 100 | 0.109 | 10 | 10 | 0 | none |
| nex-agi/nex-n2.5-mini | Coding (HumanEval) | 85 | 100 | 0.062 | 5 | 5 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| inclusionai/ling-3.0-flash | Instruction following (IFEval) | 83 | 100 | 0.226 | 10 | 12 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| inclusionai/ling-3.0-flash | Reasoning (BBH) | 63 | 100 | 0.052 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| inclusionai/ling-3.0-flash | Facts (SimpleQA) | 16 | 100 | 0.124 | 6 | 5 | 0 | none |
| inclusionai/ling-3.0-flash | Coding (HumanEval) | 90 | 100 | 0.070 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| inclusionai/ling-3.1-flash | Instruction following (IFEval) | 83 | 100 | 0.192 | 9 | 10 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| inclusionai/ling-3.1-flash | Reasoning (BBH) | 63 | 100 | 0.103 | 6 | 6 | 6 | 20, 30, 40, 50, 60 |
| inclusionai/ling-3.1-flash | Facts (SimpleQA) | 4 | 100 | 0.052 | 2 | 2 | 0 | none |
| inclusionai/ling-3.1-flash | Coding (HumanEval) | 90 | 100 | 0.093 | 4 | 4 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| inclusionai/ling-3.0-tiny | Instruction following (IFEval) | 75 | 100 | 0.104 | 0 | 29 | 0 | 20, 30, 40, 50, 60, 70 |
| inclusionai/ling-3.0-tiny | Reasoning (BBH) | 45 | 100 | 0.056 | 0 | 9 | 9 | 20, 30, 40 |
| inclusionai/ling-3.0-tiny | Facts (SimpleQA) | 2 | 100 | 0.086 | 0 | 39 | 0 | none |
| inclusionai/ling-3.0-tiny | Coding (HumanEval) | 63 | 100 | 0.090 | 0 | 29 | 0 | 20, 30, 40, 50, 60 |
| tencent/hy4@think-off | Reasoning (BBH) | 76 | 100 | 0.472 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| tencent/hy4@think-off | Facts (SimpleQA) | 10 | 100 | 0.060 | 0 | 0 | 0 | none |
| tencent/hy4@think-off | Coding (HumanEval) | 92 | 100 | 0.234 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| openai/gpt-5.4-nano | Instruction following (IFEval) | 79 | 100 | 0.701 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70 |
| openai/gpt-5.4-nano | Reasoning (BBH) | 52 | 100 | 0.198 | 0 | 0 | 0 | 20, 30, 40, 50 |
| openai/gpt-5.4-nano | Facts (SimpleQA) | 5 | 100 | 0.062 | 0 | 0 | 0 | none |
| openai/gpt-5.4-nano | Coding (HumanEval) | 83 | 100 | 0.230 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| ibm-granite/granite-4.2-8b | Instruction following (IFEval) | 52 | 100 | 0.442 | 43 | 44 | 0 | 20, 30, 40, 50 |
| ibm-granite/granite-4.2-8b | Reasoning (BBH) | 57 | 100 | 0.402 | 28 | 29 | 29 | 20, 30, 40, 50 |
| ibm-granite/granite-4.2-8b | Facts (SimpleQA) | 1 | 100 | 0.065 | 0 | 0 | 0 | none |
| ibm-granite/granite-4.2-8b | Coding (HumanEval) | 68 | 100 | 0.478 | 27 | 29 | 0 | 20, 30, 40, 50, 60 |
| openai/gpt-oss-120b | Instruction following (IFEval) | 84 | 100 | 0.195 | 0 | 2 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-oss-120b | Reasoning (BBH) | 65 | 100 | 0.107 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| openai/gpt-oss-120b | Facts (SimpleQA) | 11 | 100 | 0.070 | 0 | 1 | 0 | none |
| openai/gpt-oss-120b | Coding (HumanEval) | 92 | 100 | 0.116 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| meta-llama/llama-3.3-70b-instruct | Instruction following (IFEval) | 90 | 100 | 0.290 | 0 | 1 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| meta-llama/llama-3.3-70b-instruct | Reasoning (BBH) | 74 | 100 | 0.240 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| meta-llama/llama-3.3-70b-instruct | Facts (SimpleQA) | 14 | 100 | 0.073 | 0 | 0 | 0 | none |
| meta-llama/llama-3.3-70b-instruct | Coding (HumanEval) | 75 | 100 | 0.231 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| openai/gpt-oss-20b | Instruction following (IFEval) | 61 | 100 | 0.220 | 24 | 25 | 0 | 20, 30, 40, 50, 60 |
| openai/gpt-oss-20b | Reasoning (BBH) | 64 | 100 | 0.089 | 1 | 1 | 4 | 20, 30, 40, 50, 60 |
| openai/gpt-oss-20b | Facts (SimpleQA) | 6 | 100 | 0.226 | 26 | 26 | 0 | none |
| openai/gpt-oss-20b | Coding (HumanEval) | 87 | 100 | 0.077 | 2 | 2 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-6-luna | Instruction following (IFEval) | 85 | 100 | 0.306 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-6-luna | Reasoning (BBH) | 37 | 100 | 0.079 | 0 | 0 | 0 | 20, 30 |
| openai/gpt-6-luna | Facts (SimpleQA) | 37 | 100 | 0.290 | 0 | 0 | 0 | 20, 30 |
| openai/gpt-6-luna | Coding (HumanEval) | 93 | 100 | 0.105 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| nex-agi/nex-n2.5-pro | Instruction following (IFEval) | 86 | 100 | 0.274 | 7 | 8 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| nex-agi/nex-n2.5-pro | Reasoning (BBH) | 56 | 100 | 0.085 | 0 | 0 | 0 | 20, 30, 40, 50 |
| nex-agi/nex-n2.5-pro | Facts (SimpleQA) | 54 | 100 | 0.247 | 4 | 4 | 0 | 20, 30, 40, 50 |
| nex-agi/nex-n2.5-pro | Coding (HumanEval) | 88 | 100 | 0.162 | 6 | 6 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| xiaomi/mimo-v2.6-flash | Instruction following (IFEval) | 86 | 100 | 0.251 | 3 | 7 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| xiaomi/mimo-v2.6-flash | Reasoning (BBH) | 78 | 100 | 0.099 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| xiaomi/mimo-v2.6-flash | Facts (SimpleQA) | 10 | 100 | 0.096 | 4 | 4 | 0 | none |
| xiaomi/mimo-v2.6-flash | Coding (HumanEval) | 91 | 100 | 0.100 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| deepseek/deepseek-v3.2 | Instruction following (IFEval) | 90 | 100 | 0.177 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| deepseek/deepseek-v3.2 | Reasoning (BBH) | 80 | 100 | 0.120 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| deepseek/deepseek-v3.2 | Facts (SimpleQA) | 17 | 100 | 0.170 | 0 | 0 | 0 | none |
| deepseek/deepseek-v3.2 | Coding (HumanEval) | 93 | 100 | 0.226 | 1 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| nvidia/nemotron-3-nano-30b-a3b | Instruction following (IFEval) | 74 | 100 | 0.415 | 17 | 19 | 0 | 20, 30, 40, 50, 60, 70 |
| nvidia/nemotron-3-nano-30b-a3b | Reasoning (BBH) | 85 | 100 | 0.199 | 4 | 4 | 4 | 20, 30, 40, 50, 60, 70, 80 |
| nvidia/nemotron-3-nano-30b-a3b | Facts (SimpleQA) | 6 | 100 | 0.130 | 0 | 0 | 0 | none |
| nvidia/nemotron-3-nano-30b-a3b | Coding (HumanEval) | 90 | 100 | 0.165 | 3 | 3 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| qwen/qwen3.7-flash | Instruction following (IFEval) | 77 | 100 | 0.333 | 12 | 19 | 0 | 20, 30, 40, 50, 60, 70 |
| qwen/qwen3.7-flash | Reasoning (BBH) | 86 | 100 | 0.219 | 6 | 7 | 7 | 20, 30, 40, 50, 60, 70, 80 |
| qwen/qwen3.7-flash | Facts (SimpleQA) | 16 | 100 | 0.165 | 1 | 1 | 0 | none |
| z-ai/glm-5.3-flash | Instruction following (IFEval) | 77 | 100 | 0.827 | 15 | 18 | 0 | 20, 30, 40, 50, 60, 70 |
| z-ai/glm-5.3-flash | Reasoning (BBH) | 41 | 100 | 0.183 | 2 | 2 | 2 | 20, 30, 40 |
| z-ai/glm-5.3-flash | Facts (SimpleQA) | 20 | 100 | 0.209 | 7 | 7 | 0 | 20 |
| z-ai/glm-5.3-flash | Coding (HumanEval) | 88 | 100 | 0.449 | 6 | 7 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| nvidia/nemotron-3.5-lightning | Instruction following (IFEval) | 59 | 100 | 0.452 | 30 | 33 | 0 | 20, 30, 40, 50 |
| nvidia/nemotron-3.5-lightning | Reasoning (BBH) | 35 | 100 | 0.210 | 10 | 10 | 11 | 20, 30 |
| nvidia/nemotron-3.5-lightning | Facts (SimpleQA) | 6 | 100 | 0.184 | 0 | 0 | 0 | none |
| nvidia/nemotron-3.5-lightning | Coding (HumanEval) | 84 | 100 | 0.229 | 4 | 4 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| openai/gpt-5.6-luna | Instruction following (IFEval) | 92 | 100 | 0.702 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| openai/gpt-5.6-luna | Reasoning (BBH) | 31 | 100 | 0.204 | 0 | 0 | 0 | 20, 30 |
| openai/gpt-5.6-luna | Facts (SimpleQA) | 31 | 100 | 0.730 | 0 | 0 | 0 | 20, 30 |
| openai/gpt-5.6-luna | Coding (HumanEval) | 91 | 100 | 0.310 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| stepfun/step-3.5-flash | Reasoning (BBH) | 77 | 100 | 0.511 | 14 | 14 | 14 | 20, 30, 40, 50, 60, 70 |
| stepfun/step-3.5-flash | Facts (SimpleQA) | 17 | 100 | 0.257 | 10 | 10 | 0 | none |
| stepfun/step-3.5-flash | Coding (HumanEval) | 73 | 100 | 0.643 | 25 | 25 | 0 | 20, 30, 40, 50, 60, 70 |
| prism-ml/ternary-bonsai-2-9b | Instruction following (IFEval) | 62 | 100 | 0.368 | 29 | 32 | 0 | 20, 30, 40, 50, 60 |
| prism-ml/ternary-bonsai-2-9b | Reasoning (BBH) | 74 | 100 | 0.278 | 15 | 18 | 18 | 20, 30, 40, 50, 60, 70 |
| prism-ml/ternary-bonsai-2-9b | Facts (SimpleQA) | 1 | 100 | 0.439 | 71 | 71 | 0 | none |
| prism-ml/ternary-bonsai-2-9b | Coding (HumanEval) | 74 | 100 | 0.372 | 20 | 22 | 0 | 20, 30, 40, 50, 60, 70 |
| minimax/minimax-m3.1-flash | Reasoning (BBH) | 76 | 100 | 0.306 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70 |
| minimax/minimax-m3.1-flash | Facts (SimpleQA) | 5 | 100 | 0.980 | 21 | 21 | 0 | none |
| minimax/minimax-m3.1-flash | Coding (HumanEval) | 92 | 100 | 0.358 | 2 | 2 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| qwen/qwen3.8-flash | Reasoning (BBH) | 86 | 100 | 0.313 | 2 | 2 | 2 | 20, 30, 40, 50, 60, 70, 80 |
| qwen/qwen3.8-flash | Facts (SimpleQA) | 22 | 100 | 0.482 | 3 | 3 | 0 | 20 |
| qwen/qwen3.8-flash | Coding (HumanEval) | 87 | 100 | 0.430 | 6 | 6 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| deepseek/deepseek-v4.1-flash | Reasoning (BBH) | 50 | 100 | 0.343 | 3 | 3 | 3 | 20, 30, 40, 50 |
| deepseek/deepseek-v4.1-flash | Facts (SimpleQA) | 41 | 100 | 0.952 | 8 | 8 | 0 | 20, 30, 40 |
| deepseek/deepseek-v4.1-flash | Coding (HumanEval) | 94 | 100 | 0.490 | 3 | 3 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| z-ai/glm-4.7-flash | Reasoning (BBH) | 67 | 100 | 0.567 | 12 | 12 | 12 | 20, 30, 40, 50, 60 |
| z-ai/glm-4.7-flash | Facts (SimpleQA) | 7 | 100 | 0.370 | 10 | 10 | 0 | none |
| z-ai/glm-4.7-flash | Coding (HumanEval) | 81 | 100 | 0.643 | 9 | 10 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| bytedance-seed/seed-2.0-mini | Reasoning (BBH) | 81 | 100 | 0.422 | 0 | 1 | 1 | 20, 30, 40, 50, 60, 70, 80 |
| bytedance-seed/seed-2.0-mini | Facts (SimpleQA) | 15 | 100 | 0.383 | 7 | 7 | 0 | none |
| bytedance-seed/seed-2.0-mini | Coding (HumanEval) | 87 | 100 | 0.557 | 4 | 5 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemini-3.7-flash | Reasoning (BBH) | 86 | 100 | 1.604 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80 |
| google/gemini-3.7-flash | Facts (SimpleQA) | 62 | 100 | 1.191 | 0 | 0 | 0 | 20, 30, 40, 50, 60 |
| google/gemini-3.7-flash | Coding (HumanEval) | 92 | 100 | 2.236 | 0 | 0 | 0 | 20, 30, 40, 50, 60, 70, 80, 90 |
| minimax/minimax-m2.5 | Reasoning (BBH) | 75 | 100 | 1.400 | 6 | 6 | 6 | 20, 30, 40, 50, 60, 70 |
| minimax/minimax-m2.5 | Facts (SimpleQA) | 7 | 100 | 2.809 | 46 | 46 | 0 | none |
| minimax/minimax-m2.5 | Coding (HumanEval) | 82 | 100 | 1.367 | 5 | 5 | 0 | 20, 30, 40, 50, 60, 70, 80 |

## Table 4: the fresh half

| Kind of job | Setting | First half | Fresh half | Paper bars held |
|---|---|---|---|---|
| Instruction following (IFEval) | amazon/nova-micro-v1 | 80 of 100 | 82 of 100 | 80 |
| Instruction following (IFEval) | google/gemma-4-26b-a4b-it | 86 of 100 | 91 of 100 | 80, 90 |
| Instruction following (IFEval) | prism-ml/ternary-bonsai-2-9b@think-off | 80 of 100 | 83 of 100 | 80 |
| Instruction following (IFEval) | meta-llama/llama-3.3-70b-instruct | 90 of 100 | 91 of 100 | 80, 90 |
| Instruction following (IFEval) | deepseek/deepseek-v3.2 | 90 of 100 | 89 of 100 | 80 |
| Instruction following (IFEval) | openai/gpt-5.6-luna | 92 of 100 | 88 of 100 | 80 |
| Reasoning (BBH) | qwen/qwen3.7-flash@think-off | 88 of 100 | 84 of 100 | 80 |
| Reasoning (BBH) | google/gemma-4-26b-a4b-it | 83 of 100 | 83 of 100 | 80 |
| Reasoning (BBH) | google/gemma-4-31b-it | 85 of 100 | 85 of 100 | 80 |
| Coding (HumanEval) | qwen/qwen3.7-flash@think-off | 88 of 100 | 59 of 64 | 80, 90 |
| Coding (HumanEval) | google/gemma-4-26b-a4b-it | 95 of 100 | 60 of 64 | 80, 90 |
| Coding (HumanEval) | upstage/solar-mini4 | 81 of 100 | 59 of 64 | 80, 90 |
| Coding (HumanEval) | inclusionai/ling-3.0-flash | 90 of 100 | 59 of 64 | 80, 90 |
| Coding (HumanEval) | inclusionai/ling-3.1-flash | 90 of 100 | 61 of 64 | 80, 90, 95 |

14 setting and kind pairs answered the fresh half.

## Table 5: Standard Compute on the same tasks

Flat rate, so no price. These rows never enter the live table.

| Kind of job | Model | First half | Fresh half | Bars hit on the first half | First half, 95% range |
|---|---|---|---|---|---|
| Instruction following (IFEval) | stdcmpt/StandardCompute | 89 of 100 | 89 of 100 | 20, 30, 40, 50, 60, 70, 80 | 81 to 94 |
| Instruction following (IFEval) | stdcmpt/deepseek/deepseek-v4-flash | 85 of 100 | 91 of 100 | 20, 30, 40, 50, 60, 70, 80 | 77 to 91 |
| Instruction following (IFEval) | stdcmpt/deepseek/deepseek-v4-flash-0731 | 86 of 100 | 89 of 100 | 20, 30, 40, 50, 60, 70, 80 | 78 to 92 |
| Instruction following (IFEval) | stdcmpt/deepseek/deepseek-v4-pro | 91 of 100 | 91 of 100 | 20, 30, 40, 50, 60, 70, 80, 90 | 84 to 95 |
| Instruction following (IFEval) | stdcmpt/deepseek/deepseek-v4-pro-0813 | 78 of 100 | 85 of 100 | 20, 30, 40, 50, 60, 70 | 69 to 85 |
| Instruction following (IFEval) | stdcmpt/deepseek/deepseek-v4.1-flash | 78 of 100 | 82 of 100 | 20, 30, 40, 50, 60, 70 | 69 to 85 |
| Instruction following (IFEval) | stdcmpt/deepseek/deepseek-v4.1-flash-1017 | 90 of 100 | 93 of 100 | 20, 30, 40, 50, 60, 70, 80, 90 | 83 to 94 |
| Instruction following (IFEval) | stdcmpt/google/gemini-3.5-flash-lite | 84 of 100 | 92 of 100 | 20, 30, 40, 50, 60, 70, 80 | 76 to 90 |
| Instruction following (IFEval) | stdcmpt/google/gemini-3.8-flash | 93 of 100 | 94 of 100 | 20, 30, 40, 50, 60, 70, 80, 90 | 86 to 97 |
| Instruction following (IFEval) | stdcmpt/minimax/minimax-m3 | 73 of 100 | 75 of 100 | 20, 30, 40, 50, 60, 70 | 64 to 81 |
| Instruction following (IFEval) | stdcmpt/minimax/minimax-m3.1-flash | 76 of 100 | 80 of 100 | 20, 30, 40, 50, 60, 70 | 67 to 83 |
| Instruction following (IFEval) | stdcmpt/mistralai/mistral-large-4-0 | 63 of 100 | 71 of 100 | 20, 30, 40, 50, 60 | 53 to 72 |
| Instruction following (IFEval) | stdcmpt/moonshotai/kimi-k3 | 86 of 100 | 85 of 100 | 20, 30, 40, 50, 60, 70, 80 | 78 to 92 |
| Instruction following (IFEval) | stdcmpt/moonshotai/kimi-k3.1-pro | 87 of 100 | 87 of 100 | 20, 30, 40, 50, 60, 70, 80 | 79 to 92 |
| Instruction following (IFEval) | stdcmpt/openai/gpt-5.6-luna | 90 of 100 | 91 of 100 | 20, 30, 40, 50, 60, 70, 80, 90 | 83 to 94 |
| Instruction following (IFEval) | stdcmpt/openai/gpt-6-luna | 87 of 100 | 86 of 100 | 20, 30, 40, 50, 60, 70, 80 | 79 to 92 |
| Instruction following (IFEval) | stdcmpt/openai/gpt-6.1-sol | 94 of 100 | 90 of 100 | 20, 30, 40, 50, 60, 70, 80, 90 | 88 to 97 |
| Instruction following (IFEval) | stdcmpt/openai/gpt-6.1-terra | 95 of 100 | 92 of 100 | 20, 30, 40, 50, 60, 70, 80, 90, 95 | 89 to 98 |
| Instruction following (IFEval) | stdcmpt/qwen/qwen3.7-flash | 79 of 100 | 77 of 100 | 20, 30, 40, 50, 60, 70 | 70 to 86 |
| Instruction following (IFEval) | stdcmpt/qwen/qwen3.7-max | 69 of 100 | 81 of 100 | 20, 30, 40, 50, 60 | 59 to 77 |
| Instruction following (IFEval) | stdcmpt/qwen/qwen3.7-plus | 68 of 100 | 69 of 100 | 20, 30, 40, 50, 60 | 58 to 76 |
| Instruction following (IFEval) | stdcmpt/qwen/qwen3.8-27b | 95 of 100 | 92 of 100 | 20, 30, 40, 50, 60, 70, 80, 90, 95 | 89 to 98 |
| Instruction following (IFEval) | stdcmpt/qwen/qwen3.8-flash | 87 of 100 | 87 of 100 | 20, 30, 40, 50, 60, 70, 80 | 79 to 92 |
| Instruction following (IFEval) | stdcmpt/x-ai/grok-4.3 | 93 of 100 | 96 of 100 | 20, 30, 40, 50, 60, 70, 80, 90 | 86 to 97 |
| Instruction following (IFEval) | stdcmpt/xiaomi/mimo-v2.6-flash | 89 of 100 | 82 of 100 | 20, 30, 40, 50, 60, 70, 80 | 81 to 94 |
| Instruction following (IFEval) | stdcmpt/xiaomi/mimo-v2.6-pro | 77 of 100 | 82 of 100 | 20, 30, 40, 50, 60, 70 | 68 to 84 |
| Instruction following (IFEval) | stdcmpt/z-ai/glm-5.2 | 89 of 100 | 89 of 100 | 20, 30, 40, 50, 60, 70, 80 | 81 to 94 |
| Instruction following (IFEval) | stdcmpt/z-ai/glm-5.3 | 70 of 100 | 76 of 100 | 20, 30, 40, 50, 60, 70 | 60 to 78 |
| Instruction following (IFEval) | stdcmpt/z-ai/glm-5.3-flash | 79 of 100 | 74 of 100 | 20, 30, 40, 50, 60, 70 | 70 to 86 |
| Reasoning (BBH) | stdcmpt/StandardCompute | 64 of 100 | 63 of 100 | 20, 30, 40, 50, 60 | 54 to 73 |
| Reasoning (BBH) | stdcmpt/deepseek/deepseek-v4-flash | 68 of 100 | 66 of 100 | 20, 30, 40, 50, 60 | 58 to 76 |
| Reasoning (BBH) | stdcmpt/deepseek/deepseek-v4-flash-0731 | 38 of 100 | 43 of 100 | 20, 30 | 29 to 48 |
| Reasoning (BBH) | stdcmpt/deepseek/deepseek-v4-pro-0813 | 38 of 100 | 39 of 100 | 20, 30 | 29 to 48 |
| Reasoning (BBH) | stdcmpt/deepseek/deepseek-v4.1-flash | 45 of 100 | 49 of 100 | 20, 30, 40 | 36 to 55 |
| Reasoning (BBH) | stdcmpt/deepseek/deepseek-v4.1-flash-1017 | 43 of 100 | 44 of 100 | 20, 30, 40 | 34 to 53 |
| Reasoning (BBH) | stdcmpt/google/gemini-3.5-flash-lite | 89 of 100 | 86 of 100 | 20, 30, 40, 50, 60, 70, 80 | 81 to 94 |
| Reasoning (BBH) | stdcmpt/google/gemini-3.8-flash | 84 of 100 | 79 of 100 | 20, 30, 40, 50, 60, 70, 80 | 76 to 90 |
| Reasoning (BBH) | stdcmpt/minimax/minimax-m3 | 47 of 100 | 49 of 100 | 20, 30, 40 | 38 to 57 |
| Reasoning (BBH) | stdcmpt/minimax/minimax-m3.1-flash | 71 of 100 | 67 of 100 | 20, 30, 40, 50, 60, 70 | 62 to 79 |
| Reasoning (BBH) | stdcmpt/mistralai/mistral-large-4-0 | 27 of 100 | 22 of 100 | 20 | 19 to 36 |
| Reasoning (BBH) | stdcmpt/moonshotai/kimi-k3.1-pro | 51 of 100 | 46 of 100 | 20, 30, 40, 50 | 41 to 61 |
| Reasoning (BBH) | stdcmpt/openai/gpt-5.6-luna | 32 of 100 | 32 of 100 | 20, 30 | 24 to 42 |
| Reasoning (BBH) | stdcmpt/openai/gpt-6-luna | 34 of 100 | 34 of 100 | 20, 30 | 26 to 44 |
| Reasoning (BBH) | stdcmpt/openai/gpt-6.1-terra | 62 of 100 | 58 of 100 | 20, 30, 40, 50, 60 | 52 to 71 |
| Reasoning (BBH) | stdcmpt/qwen/qwen3.7-flash | 87 of 100 | 83 of 100 | 20, 30, 40, 50, 60, 70, 80 | 79 to 92 |
| Reasoning (BBH) | stdcmpt/qwen/qwen3.7-plus | 89 of 100 | 86 of 100 | 20, 30, 40, 50, 60, 70, 80 | 81 to 94 |
| Reasoning (BBH) | stdcmpt/qwen/qwen3.8-27b | 87 of 100 | 85 of 100 | 20, 30, 40, 50, 60, 70, 80 | 79 to 92 |
| Reasoning (BBH) | stdcmpt/qwen/qwen3.8-flash | 84 of 100 | 75 of 100 | 20, 30, 40, 50, 60, 70, 80 | 76 to 90 |
| Reasoning (BBH) | stdcmpt/x-ai/grok-4.3 | 49 of 100 | 49 of 100 | 20, 30, 40 | 39 to 59 |
| Reasoning (BBH) | stdcmpt/xiaomi/mimo-v2.6-flash | 79 of 100 | 74 of 100 | 20, 30, 40, 50, 60, 70 | 70 to 86 |
| Reasoning (BBH) | stdcmpt/xiaomi/mimo-v2.6-pro | 73 of 100 | 67 of 100 | 20, 30, 40, 50, 60, 70 | 64 to 81 |
| Reasoning (BBH) | stdcmpt/z-ai/glm-5.2 | 66 of 100 | 68 of 100 | 20, 30, 40, 50, 60 | 56 to 74 |
| Reasoning (BBH) | stdcmpt/z-ai/glm-5.3 | 65 of 100 | 60 of 100 | 20, 30, 40, 50, 60 | 55 to 74 |
| Reasoning (BBH) | stdcmpt/z-ai/glm-5.3-flash | 59 of 100 | 51 of 100 | 20, 30, 40, 50 | 49 to 68 |

## Spend and receipts

- Instruction following (IFEval): $1.6222 of the $1.70 cap.
- Reasoning (BBH): $1.1789 of the $1.50 cap.
- Facts (SimpleQA): $2.2386 of the $2.50 cap.
- Coding (HumanEval): $1.2930 of the $1.30 cap.
- The grader: $1.0895 of the $1.35 cap.
- Receipts: 212 stage lines, which sum to $6.3327.

## Limits

- The sets are public. A model may have seen them in training. The fresh half guards against luck, not against memory.
- SimpleQA is read by a model. The grader can be wrong, and a wrong grade counts for or against a setting.
- HumanEval covers function level coding only. It says nothing about repository work.
- A setting the cap left unmeasured has no row. Absence is not a score.
- No bar below 80 is an option. The ladder below 80 is internal reading.
