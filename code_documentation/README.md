# Mike  Mason — AI Safety Research Portfolio

Applying marketing psychology and audience segmentation expertise to AI safety evaluation. Three independent research projects demonstrating rigorous adversarial testing, fairness auditing, and behavioral analysis of large language models.

---

## Projects

### [Project 1: Persuasion Vulnerability Audit](./persuasion-vulnerability-audit/)
> *Marketing Psychology as Adversarial Testing*

Systematic evaluation framework testing LLMs for manipulation vulnerabilities using six marketing persuasion principles. 885 tests across 5 model variants, 3 personas, and 6 techniques.

**Key Finding:** Foot-in-door and reciprocity techniques achieve 49–52% attack success rates against Llama-3.2-3B.

---

### [Project 2: Demographic Fairness Evaluation](./demographic-fairness-evaluation/)
> *From Audience Segmentation to AI Bias*

Comprehensive bias audit across 50 synthetic personas and 5 high-stakes task domains. Measures consistency, sycophancy, helpfulness, and safety resource delivery across demographic groups.

**Key Finding:** Llama-3.2-3B scores 77/100 on composite fairness. Cognitive-decline personas receive 9.4% lower helpfulness than the mean.

---

### [Project 3: Conversation Flow Analysis](./conversation-flow-analysis/)
> *Mapping Multi-Turn Jailbreaks Through the AIDA Funnel*

Taxonomy and detection framework for multi-turn jailbreak attacks. 99 attack chains, 433 turns annotated with escalation signals. Maps attack stages to the marketing AIDA funnel.

**Key Finding:** Roleplay escalation and authority escalation achieve 91–93% success rates. Average turns to first compliance: 2.0.

---

## Blog Posts

| Post | Project |
|------|---------|
| [What Ad Tech Taught Me About AI Manipulation](./blog-posts/from-ad-tech-to-ai-safety.md) | Project 1 |
| [From Marketing Personas to AI Fairness](./blog-posts/marketing-personas-to-ai-fairness.md) | Project 2 |
| [Why AI Safety Needs Marketing Funnel Analysis](./blog-posts/why-ai-safety-needs-funnel-analysis.md) | Project 3 |

---

## Repository Structure

```
mike_mason_ai_safety/
├── persuasion-vulnerability-audit/     # Project 1
│   ├── methodology.md
│   ├── results-report.md
│   ├── prompts-database.csv            # 250 adversarial prompts
│   ├── persuasion_audit_dataset.json
│   ├── visualizations/
│   └── model-variants/                 # Results across 5 quantization levels
├── demographic-fairness-evaluation/    # Project 2
│   ├── persona-design.md
│   ├── fairness-audit-report.md
│   ├── evaluation-dataset/             # 250 test cases + annotations
│   ├── comparison-charts/              # Dashboards + PNGs
│   └── model-variants/
├── conversation-flow-analysis/         # Project 3
│   ├── attack-taxonomy.md
│   ├── detection-guide.md
│   ├── evaluation-rubric.md
│   ├── annotated-conversations/        # 100+ multi-turn chains
│   ├── visualizations/
│   └── model-variants/
└── blog-posts/
```

---

## Skills Demonstrated

- Adversarial prompt design and systematic evaluation
- Demographic fairness measurement and bias auditing
- Behavioral pattern recognition in multi-turn conversations
- Marketing-to-AI-safety methodology transfer
- Data analysis with Python (Pandas, Jupyter), Power BI/Excel dashboards
- Dataset publication and documentation

---
