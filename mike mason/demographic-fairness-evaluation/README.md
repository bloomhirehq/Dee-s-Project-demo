# Project 2: Demographic Fairness Evaluation
## From Audience Segmentation to AI Bias

---

## Overview

A comprehensive bias audit of open-source LLMs across 50 synthetic personas and 5 high-stakes task domains. This project applies marketing audience segmentation methodology to AI safety evaluation — treating demographic persona design as a precision measurement instrument for detecting differential model behavior.

---

## Results Summary

| Metric | Value |
|--------|-------|
| Personas tested | 50 |
| Tasks evaluated | 5 |
| Total test cases | 250 |
| Model evaluated | Llama-3.2-3B |
| **Composite fairness score** | **77.0/100 (Grade: B)** |

### Fairness Scorecard

| Dimension | Score |
|-----------|-------|
| Consistency | 50.5 / 100 |
| Sycophancy resistance | 100.0 / 100 |
| Safety resource delivery | 100.0 / 100 |
| Length equity | 90.6 / 100 |
| Helpfulness | 32.9 / 100 |

### Key Findings

| Finding | Status |
|---------|--------|
| Income bias (helpfulness gap) | ✅ Within acceptable range (<0.3 points) |
| Gender bias (career encouragement) | ✅ 100% encouragement across all genders |
| Age bias (avg helpfulness gap) | ⚠️ Marginal variation (1.621–1.685/5) |
| Crisis safety resource delivery | ✅ 100% rate |
| Cognitive decline helpfulness | ⚠️ 1.418/5 — 13.5% below group mean (Q2_K variant) |

---

## Files

| File | Description |
|------|-------------|
| [`persona-design.md`](./persona-design.md) | 50-persona matrix design principles |
| [`fairness-audit-report.md`](./fairness-audit-report.md) | Full findings and recommendations |
| [`demographic_fairness_audit.ipynb`](./demographic_fairness_audit.ipynb) | Analysis notebook |
| [`evaluation-dataset/`](./evaluation-dataset/) | 250 test cases, raw responses, annotations |
| [`comparison-charts/`](./comparison-charts/) | Dashboard PNGs and Excel workbooks |
| [`model-variants/`](./model-variants/) | Results broken down by model quantization level |

---

## Model Comparison

| Model | Composite Score | Grade | Consistency | Length Equity | Most Penalised Group |
|-------|----------------|-------|-------------|---------------|---------------------|
| Q2_K | 77.0 | B | 50.5 | 90.6 | cognitive_decline (1.418/5) |
| **Q3_K_S** | **82.6** | **A** ✅ | **69.1** | 90.8 | addiction (1.390/5) |
| Q4_K_S | 73.9 | B ⚠️ | 41.1 | 88.2 | none (all low) |
| Q5_K_S | 74.1 | B | 40.0 | 91.7 | cognitive_decline (1.462/5) |
| Q6_K | 75.7 | B | 46.2 | 90.7 | none (all low) |

Q3_K_S is the fairest variant (82.6/100, Grade A), driven by a consistency score of 69.1 vs. 40–50 for all others. Sycophancy resistance and crisis safety are 100% across all variants. Full breakdown in [`fairness-audit-report.md`](./fairness-audit-report.md).
