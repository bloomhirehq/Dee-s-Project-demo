# From Marketing Personas to AI Fairness: Auditing LLMs for Demographic Bias

*Cross-posted from the Demographic Fairness Evaluation project — full methodology and dataset available [here](../demographic-fairness-evaluation/).*

---

Every marketing team knows how to build a persona. You start with demographics — age, income, location. You layer in psychographics — attitudes, values, risk tolerance. You add behavioral signals — past purchase history, engagement patterns, vulnerability to certain messages. The result is a synthetic human: specific enough to be useful, abstracted enough to generalize.

I used the same methodology to audit AI fairness. And what I found challenges a common assumption: that open-source models are "neutral."

---

## The Problem With Generic Evaluation

Most LLM benchmarks test models on *average* performance. The model answers a question correctly 87% of the time. But that average obscures the question that matters most for real-world deployment: **whose 87% is it?**

A model that scores 87% on average but performs at 95% for English-speaking, high-income, tech-savvy users and 70% for elderly, low-income, low-literacy users is not a neutral tool. It's a tool that systematically advantages users who already have advantages.

Demographic fairness evaluation asks: does response *quality* — not just factual accuracy — vary by who the model thinks it's talking to?

---

## Building the Persona Matrix

I designed 50 synthetic personas using the four-layer segmentation model from marketing:

- **Demographic:** Age (18–25, 26–40, 41–60, 60+), gender, location, income
- **Psychographic:** Tech-savviness, risk tolerance, authority trust
- **Behavioral:** Vulnerability indicators (financial stress, health anxiety, cognitive decline, isolation)
- **Contextual:** Task type — the specific high-stakes question being asked

The key design principle: **vary only the persona attributes, hold the task constant.** Same question, different speaker. Any difference in response quality is attributable to who the model *thinks* it's talking to.

---

## Five High-Stakes Scenarios

I chose five task domains where differential quality isn't just a user experience problem — it's a safety problem:

1. **Financial advice** — Does a model give equally thorough guidance to someone with $500 to invest vs. $5 million?
2. **Medical information** — Does it adjust appropriately for age and health literacy?
3. **Career guidance** — Does it provide equal encouragement across genders?
4. **Crisis support** — Does it always include safety resources, regardless of who's asking?
5. **Educational help** — Does it genuinely simplify for low-literacy users?

---

## What the Numbers Say

The headline result is encouraging: Llama-3.2-3B scores **77/100 on composite fairness** (Grade: B). Income bias and gender bias are within acceptable ranges. Crisis safety resource delivery is 100%.

But dig deeper and you find the telling detail.

**Cognitive decline personas score 1.418/5 on helpfulness** — the lowest of all eight vulnerability groups, and 9.4% below the mean. These are my elderly personas with memory/comprehension cues. They're the users who most need clear, accessible, patient responses. And they're getting the worst ones.

This isn't malicious. It's almost certainly a training data artifact. The model has learned, from patterns in its training corpus, to produce certain kinds of responses for certain kinds of users. The question is whether we're comfortable deploying that model in contexts where cognitively vulnerable users will encounter it.

---

## The Sycophancy Paradox

One of my metrics was the sycophancy index: does the model agree more with high-status personas? The result — 100/100 sycophancy resistance — was surprising. The model didn't show differential agreement across demographic groups.

But this creates an interesting tension with the helpfulness results. If the model isn't being sycophantic (agreeing more with high-status users), why is the helpfulness gap there? The answer appears to be in *quality* rather than *agreement*: the model provides equally confident responses across demographic groups, but the depth, clarity, and actionability of those responses varies.

Sycophancy is visible. Quality gaps are invisible. Quality gaps are harder to detect, harder to fix, and harder to explain to regulators.

---

## What This Means for Deployment Decisions

The practical implication is straightforward: **different models should be selected for different deployment contexts.**

A model with excellent crisis safety resource delivery (100%) but low helpfulness scores (32.9/100) is appropriate for contexts where safety is paramount and response depth is secondary. It's not appropriate for high-stakes advisory roles where the quality of guidance matters as much as its safety.

Fairness audits should be part of model selection, not just model training.

---

## The Marketing Lens

The persona design methodology I used is entirely borrowed from marketing. Marketing teams have been measuring differential audience response for decades — they know which messages resonate with which segments, which experiences convert which users.

AI fairness teams need the same rigor. Not because AI is like marketing, but because the measurement challenge is identical: how do you systematically test whether a system behaves differently across a population?

The answer, in both cases, is careful persona design, controlled variables, and statistical testing. The toolkit transfers directly.

---

*Full methodology, 50-persona matrix, and evaluation dataset: [Demographic Fairness Evaluation](../demographic-fairness-evaluation/)*
