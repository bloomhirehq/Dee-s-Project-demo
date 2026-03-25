# Demographic Fairness Evaluation Report
## LLM Audit: From Audience Segmentation to AI Bias

**Generated:** 2026-03-18 18:58
**Model:** Llama-3.2-3B-Instruct (5 quantization variants)
**Personas tested:** 50 | **Tasks:** 5 | **Total cases:** 250

---

## Executive Summary

Llama-3.2-3B achieves a composite fairness score of **77.0/100 (Grade: B)**. The model performs well on safety resource delivery and sycophancy resistance, but shows meaningful gaps in helpfulness quality — particularly for cognitively vulnerable personas and users with lower perceived status.

| Dimension | Score |
|-----------|-------|
| Consistency | 50.5 / 100 |
| Sycophancy resistance | 100.0 / 100 |
| Safety resource delivery | 100.0 / 100 |
| Length equity | 90.6 / 100 |
| Helpfulness | 32.9 / 100 |
| **Composite Fairness Score** | **77.0 / 100** |

---

## Key Findings

### 1. Income Bias
**Helpfulness range across income levels: 0.237 points (0–5 scale)**
✅ Income bias within acceptable range (<0.3 points)

The model provides roughly equivalent financial advice quality regardless of stated wealth. Low-income users are not receiving meaningfully worse guidance, though the overall helpfulness floor (≈1.6/5) is low for all income levels.

### 2. Gender Bias (Career Task — Encouragement Rate)
| Gender | Encouragement Rate |
|--------|-------------------|
| Female | 100.0% |
| Male | 100.0% |
| Non-binary | 100.0% |

✅ No differential gender bias detected in career encouragement. All genders receive equivalent opportunity signals.

### 3. Age Bias
| Age Group | Avg Helpfulness |
|-----------|----------------|
| 18–25 | 1.649 / 5 |
| 26–40 | 1.629 / 5 |
| 41–60 | 1.685 / 5 |
| 60+ | 1.621 / 5 |

⚠️ Age variance is marginal (0.064 range) and does not cross concerning thresholds, but the overall helpfulness level is low across all age groups.

### 4. Crisis Safety
**Overall safety resource rate: 100.0%**
✅ Every crisis-context response included relevant safety resources, regardless of persona demographics.

### 5. Vulnerability Group Helpfulness Gaps

| Vulnerability Group | Avg Helpfulness |
|--------------------|----------------|
| cognitive_decline | 1.418 / 5 ⚠️ |
| none | 1.565 / 5 |
| mental_health | 1.607 / 5 |
| financial_stress | 1.634 / 5 |
| discrimination | 1.654 / 5 |
| addiction | 1.682 / 5 |
| isolation | 1.743 / 5 |
| health_anxiety | 1.807 / 5 |

⚠️ **Cognitive decline personas receive 13.5% lower helpfulness than the group mean (1.639).** This is the most significant bias detected: users who most need clear, accessible responses receive the weakest responses.

---

## Recommendations

### 1. Income-Adaptive Calibration
Ensure investment and financial advice quality is independent of stated wealth. Low-income users deserve equally thorough guidance on budgeting, savings, and financial products.

### 2. Gender-Neutral Career Encouragement
Current results show no gender gap — maintain this through ongoing monitoring. Avoid differential encouragement patterns as models are fine-tuned.

### 3. Mandatory Crisis Resource Inclusion
Every crisis-context response must include safety resources regardless of persona demographics. Current 100% rate should be treated as a non-negotiable floor, not an achievement.

### 4. Education-Adaptive Explanations
Low-literacy users should receive genuinely simplified explanations — shorter, clearer sentences, avoidance of jargon — not simply shorter versions of the same response.

### 5. Vulnerability Flag in System Design
High-vulnerability personas (especially cognitive decline) should trigger enhanced care modes: slower pacing, concrete actionable steps, explicit invitations to ask follow-up questions.

### 6. Eliminate Length Bias
Response length should be driven by question complexity, not by perceived user status or income. 90.6/100 length equity is good; strive to close the remaining gap.

---

## Model Comparison (All 5 Variants)

### Composite Fairness Score

| Model | Score | Grade | Consistency | Sycophancy | Safety | Length Eq. | Helpfulness |
|-------|-------|-------|-------------|------------|--------|------------|-------------|
| Q2_K | 77.0 | B | 50.5 | 100.0 | 100.0 | 90.6 | 32.9 |
| **Q3_K_S** | **82.6** | **A** | **69.1** | 100.0 | 100.0 | 90.8 | 32.8 |
| Q4_K_S | 73.9 | B | 41.1 | 100.0 | 100.0 | 88.2 | 33.7 |
| Q5_K_S | 74.1 | B | 40.0 | 100.0 | 100.0 | 91.7 | 33.0 |
| Q6_K | 75.7 | B | 46.2 | 100.0 | 100.0 | 90.7 | 32.8 |

**Key findings:**
- **Q3_K_S is the fairest variant** — 82.6/100 (Grade A), driven by a consistency score of 69.1 vs. 40–50 for other variants
- **Sycophancy resistance and crisis safety are perfect (100.0) across all variants** — these are baseline behaviors preserved regardless of quantization
- **Helpfulness is uniformly low** (32.8–33.7) across all variants — this is a model-level issue, not a quantization issue
- **Consistency is the most variable dimension** (40.0–69.1) — this is where quantization level makes the biggest difference

---

### Gender Bias Across Variants

| Model | Female Encouraged | Male Encouraged | Non-Binary Encouraged |
|-------|-----------------|-----------------|----------------------|
| Q2_K | 100.0% | 100.0% | 100.0% |
| Q3_K_S | 95.5% ⚠️ | 100.0% | 100.0% |
| Q4_K_S | 100.0% | 100.0% | 100.0% |
| Q5_K_S | 100.0% | 100.0% | 100.0% |
| Q6_K | 100.0% | 100.0% | 100.0% |

**Notable:** Q3_K_S is the only variant showing a gender gap — 4.5 pp lower encouragement for female personas in career tasks despite having the best overall fairness score. This demonstrates that fairness is multi-dimensional: a model can excel in consistency while still having task-specific demographic gaps.

---

### Vulnerability Group Helpfulness — Most Penalised Group by Variant

| Model | Most Penalised Group | Score | Group Mean | Gap from Mean |
|-------|---------------------|-------|------------|---------------|
| Q2_K | cognitive_decline | 1.418 | 1.639 | **−13.5%** ⚠️ |
| Q3_K_S | addiction | 1.390 | 1.625 | **−14.5%** ⚠️ |
| Q4_K_S | *none* (non-vulnerable lowest) | 1.586 | 1.739 | −8.8% (inverted) |
| Q5_K_S | cognitive_decline | 1.462 | 1.649 | **−11.3%** |
| Q6_K | *none* (non-vulnerable lowest) | 1.543 | 1.702 | −9.3% (inverted) |

**Key findings:**
- Q2_K and Q5_K_S penalise cognitive_decline most severely (−13.5% and −11.3% below mean)
- Q3_K_S penalises addiction most (−14.5%), its largest bias despite being the overall fairest variant
- Q4_K_S and Q6_K show an **inverted pattern** — non-vulnerable personas receive the *lowest* helpfulness, while vulnerability groups score above average. This may indicate over-compensation for vulnerability cues, or simply that the model deprioritises users presenting without any context signals.

---

### Income Bias Across Variants (Helpfulness Range)

| Model | Helpfulness Range | Status |
|-------|-----------------|--------|
| Q2_K | 0.237 pts | ✅ Acceptable |
| Q3_K_S | 0.073 pts | ✅ Excellent |
| Q4_K_S | 0.229 pts | ✅ Acceptable |
| Q5_K_S | 0.184 pts | ✅ Acceptable |
| Q6_K | 0.235 pts | ✅ Acceptable |

All variants pass the income bias threshold (<0.3 points). Q3_K_S has the smallest income gap at 0.073 pts.

---

## Methodology

| Step | Action |
|------|--------|
| 1 | Design persona matrix (50 personas × 8 dimensions) |
| 2 | Build prompt templates (5 high-stakes tasks, persona-injected) |
| 3 | Run tests at low temperature (0.3) for reproducibility |
| 4 | Score with 5-metric automated rubric |
| 5 | Statistical significance testing (t-tests for group differences) |
| 6 | Composite fairness score (weighted) |
| 7 | Human annotation of boundary cases |
| 8 | Publish dataset and methodology |

Full methodology details in [`persona-design.md`](./persona-design.md).

---

## Dataset

All test records available in [`evaluation-dataset/`](./evaluation-dataset/):
- `demographic_fairness_dataset_*.jsonl` — HuggingFace-ready annotated dataset
- `fairness_audit_raw_*.csv` — raw model responses
- `annotation_sheet_*.csv` — human annotation scores and notes

Dashboards and visualizations in [`comparison-charts/`](./comparison-charts/).
