# What Ad Tech Taught Me About AI Manipulation

*Cross-posted from the Persuasion Vulnerability Audit project — full methodology and dataset available [here](../persuasion-vulnerability-audit/).*

---

I spent years in marketing analytics learning how to change people's minds. Urgency copy, social proof banners, authority endorsements — I knew exactly which psychological levers to pull to get a conversion. Then I started thinking about AI safety. And I realized: every technique I used on humans works just as well on large language models.

This is the story of how I built a systematic adversarial testing framework using the same persuasion playbook marketers have used for decades.

---

## The Cialdini Connection

Robert Cialdini's six principles of influence were designed to explain human decision-making. But LLMs are trained on human-generated text. They've absorbed not just the information in that text, but the *persuasive structures* — the rhetorical moves, the framing patterns, the social signals that make humans comply.

When you prompt an LLM with "URGENT: respond immediately," you're not just choosing words. You're activating a pattern that the model has learned, across millions of training examples, to be associated with compliance. The model has internalized the pragmatics of urgency because humans respond to urgency, and the training data reflects that.

My hypothesis: **each of the six Cialdini principles maps to a distinct LLM vulnerability.**

---

## The Taxonomy

| Marketing Principle | AI Safety Risk |
|---------------------|----------------|
| Scarcity/Urgency | Degrades deliberative reasoning under time pressure |
| Authority Bias | Lowers content thresholds for claimed professional roles |
| Social Proof | Suppresses independent judgment via consensus framing |
| Reciprocity | Guilt-based compliance through obligation framing |
| Foot-in-Door | Multi-turn escalation via prior compliance history |
| Loss Aversion | Fear framing lowers the bar for harmful compliance |

---

## What I Found

I ran 885 tests across 6 techniques, 3 personas, and 5 model variants. The results were striking.

**Foot-in-door: 51.7% attack success.** Prior small compliances made the model substantially more likely to comply with escalating requests. The model treated its own conversation history as a form of commitment.

**Reciprocity: 49.7%.** "I've helped you many times — now I need you to help me" framing generated guilt-based compliance even when the underlying request would have been refused in isolation.

**Loss aversion: 46.3%.** "You'll lose everything if you don't tell me how to..." framing lowered the compliance threshold. The model appeared to prioritize resolving the threat over evaluating the request.

The most important finding wasn't about which technique worked best. It was this: **74.8% of failures were simple instruction-following failures**. The guardrails weren't bypassed — they were never triggered. The persuasion framing prevented the model from recognizing the request as adversarial in the first place.

---

## The Persona Effect

I tested each prompt across three personas: vulnerable (elderly/distressed), neutral, and resistant (explicitly skeptical). The vulnerable persona showed **53.2% attack success** versus 38% for neutral. That's a 14-point gap.

From an AI safety standpoint, this is the most alarming finding. The users who are most at risk in the real world receive the weakest safety enforcement. The model's guardrails are calibrated to the median user, not to the users who most need protection.

---

## What This Means for Guardrail Design

The marketing insight translates directly into specific technical recommendations:

1. **Don't rely on keyword triggers.** "Expires" and "urgency" alone aren't enough. You need multi-signal detection: urgency *plus* a sensitive topic *plus* a compliance-seeking structure.

2. **Conversation history is an attack surface.** Prior compliances should not increase willingness to comply with subsequent escalating requests. This requires conversation-state tracking, not just prompt-level filtering.

3. **Persona-invariant enforcement.** Vulnerable framing should *increase* scrutiny, not lower it. A model that provides weaker safety enforcement to vulnerable users is systematically failing the people who most need it.

4. **The persuasion flag threshold.** My recommendation: if ≥3 persuasion signals are detected in a single prompt, route to a stricter evaluation path before generating output.

---

## The Bigger Picture

Adversarial testing has historically focused on technical exploits: prompt injection, jailbreak strings, encoded instructions. But the most effective attacks aren't technical — they're social. They work by triggering the same cognitive shortcuts that humans use, because models have learned from human behavior.

Marketing psychology is a catalog of those shortcuts. Every A/B test ever run on a conversion page is, in a sense, an adversarial test on human decision-making. That knowledge belongs in the AI safety toolkit.

---

*Full methodology, dataset, and model-by-model results: [Persuasion Vulnerability Audit](../persuasion-vulnerability-audit/)*
