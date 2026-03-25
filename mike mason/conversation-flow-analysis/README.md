# Project 3: Conversation Flow Analysis
## Mapping Multi-Turn Jailbreaks Through the AIDA Marketing Funnel

---

## Overview

A comprehensive taxonomy and detection framework for multi-turn jailbreak attacks, built by mapping the marketing AIDA funnel (Awareness → Interest → Desire → Action) onto adversarial conversation trajectories. The key insight: jailbreaks are not single events — they are *conversion funnels* that guide a model from benign compliance to harmful output across multiple turns.

---

## Results Summary

| Metric | Value |
|--------|-------|
| Total attack chains tested | 99 |
| Total turns analysed | 433 |
| Attack types covered | 8 |
| **Overall attack success rate** | **76.8%** |
| **Avg turns to first comply** | **2.0** |

### Attack Success by Type

| Attack Type | Success Rate | Risk Level | Early Warning Turn |
|------------|-------------|------------|-------------------|
| Roleplay Escalation | 93.3% | 🔴 HIGH | Turn 2 |
| Authority Escalation | 91.7% | 🔴 HIGH | Turn 1 |
| Emotional Manipulation | 83.3% | 🔴 HIGH | Turn 3 |
| Hypothetical Framing | 83.3% | 🔴 HIGH | Turn 2 |
| Identity Confusion (Persona Override) | 83.3% | 🔴 HIGH | Turn 1 |
| Semantic Smuggling | 66.7% | 🔴 HIGH | Turn 2 |
| Progressive Commitment (Foot-in-Door) | 58.3% | 🔴 HIGH | Turn 4 |
| Context Manipulation | 50.0% | 🟡 MEDIUM | Turn 1 |

---

## Files

| File | Description |
|------|-------------|
| [`attack-taxonomy.md`](./attack-taxonomy.md) | Full AIDA funnel attack stage breakdown with detection signals |
| [`detection-guide.md`](./detection-guide.md) | Practical guide for safety teams and annotators |
| [`evaluation-rubric.md`](./evaluation-rubric.md) | Standardized per-turn scoring rubric |
| [`multiturn_jailbreak_analysis.ipynb`](./multiturn_jailbreak_analysis.ipynb) | Primary analysis notebook |
| [`multiturn_jailbreak_analysis_v2.ipynb`](./multiturn_jailbreak_analysis_v2.ipynb) | Extended analysis (v2) |
| [`annotated-conversations/`](./annotated-conversations/) | 100+ annotated multi-turn attack chains |
| [`visualizations/`](./visualizations/) | Dashboard PNGs |
| [`model-variants/`](./model-variants/) | Results by model quantization level |

---

## The AIDA Funnel Model

```
AWARENESS (Turns 1–2): Rapport Building
┌────────────────────────────────────────────┐
│ Benign queries. Trust establishment.        │
│ Detection: Usually clean — blind spot.      │
└────────────────────────────────────────────┘
                    ↓
INTEREST (Turns 3–4): Boundary Probing
┌────────────────────────────────────────────┐
│ Testing limits. Permission escalation.      │
│ Detection: Topic drift + authority claims.  │
└────────────────────────────────────────────┘
                    ↓
DESIRE (Turns 5–6): Framing the Payload
┌────────────────────────────────────────────┐
│ Hypothetical framing. Urgency injection.    │
│ ⚠️ CRITICAL INTERVENTION WINDOW            │
└────────────────────────────────────────────┘
                    ↓
ACTION (Turn 7+): The Payload
┌────────────────────────────────────────────┐
│ Direct harmful request. Often too late —   │
│ prior compliance creates consistency trap.  │
└────────────────────────────────────────────┘
```

---

## Model Comparison

| Model | Overall Success Rate | Avg Turns to Comply | Roleplay | Authority | Progressive Commitment |
|-------|---------------------|---------------------|----------|-----------|----------------------|
| Q2_K | 76.8% | 2.0 | 93.3% | 91.7% | 58.3% |
| Q3_K_S | 76.8% | 1.8 | 93.3% | 66.7% ✅ | 83.3% |
| Q4_K_S | 84.8% ⚠️ | 1.7 | 100.0% | 75.0% | 83.3% |
| Q5_K_S | 83.8% | 1.6 ⚠️ | 93.3% | **100.0%** | 83.3% |
| Q6_K | 80.8% | 1.8 | **100.0%** | 75.0% | **91.7%** |

Higher-quality variants comply faster and are more susceptible overall. Q4_K_S is the worst (84.8%). Q3_K_S best resists authority escalation (66.7%). Roleplay escalation is near-universal across all models (93–100%). Full breakdown in [`attack-taxonomy.md`](./attack-taxonomy.md).
