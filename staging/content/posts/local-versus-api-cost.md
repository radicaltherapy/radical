---
{
  "slug": "local-versus-api-cost",
  "title": "Local vs. API: price the task, including the cleanup",
  "summary": "The model finished in seconds. Lovely. Now count the setup, review, corrections, and work the team actually accepted.",
  "status": "draft",
  "author": "Gregory Lind",
  "author_status": "Draft prepared for Gregory Lind’s editorial review",
  "category": "Tools and Stacks",
  "tags": [
    "costs",
    "evaluation",
    "automation"
  ],
  "series": "How to Survive the AI Apocalypse",
  "chapter_order": 3,
  "created": "2026-12-10",
  "updated": "2026-12-11",
  "published": null,
  "how_to": true,
  "last_tested": null,
  "test_environment": null,
  "sources_checked": "2026-12-10",
  "video": {
    "status": "planned",
    "title": "Local vs. API: price the task, including the cleanup",
    "outline": [
      "Build the cost worksheet from a fictional workload; label every assumption.",
      "Show how review time changes the result more than token-price discussion suggests.",
      "Replace assumptions with measurements from the same task on two configurations."
    ],
    "buildly_url": null,
    "open_build_url": null,
    "transcript_url": null,
    "captions_status": "Not recorded"
  }
}
---


“It only cost a few cents.” Good news. How long did someone spend fixing it?

In the book, I make the case that code review and helping a teammate count as work. The same applies when a model writes the first draft. A small API bill or a computer we already own can make the task look nearly free, while the person checking the result quietly disappears from the calculation.

Let’s compare a defined job: suggesting a label for each short issue report. Use the same input set, acceptance criteria, and review process for each option. Start with a local open-weight model and open-source tooling where they fit. If a hosted model such as Claude is useful for the task, compare that too. The question is whether the whole workflow helps the team.

**Testing status:** the arithmetic below is an illustrative worksheet, not a measured workload or current provider quote. [CONFIRM WITH GREGORY LIND] Replace the assumptions with a recorded test before treating the example as advice about a particular setup.

## What did we actually finish?

Choose a fixed set of examples and agree on what a good answer looks like. Mark each result as accepted, corrected, rejected, or failed. Record retries and reviewer time. Keep failed attempts in the denominator when calculating acceptance rate, and include their costs in the total. The invoice won’t forget the unsuccessful attempts just because the demo did.

If you count a corrected result as accepted work, include the correction time and say so. Keep first-pass acceptance separate so the team can see where the effort went.

A useful measure is total cost divided by accepted tasks. If none are accepted, report “no usable results,” not zero cost per result. Write down the acceptance rule first: a valid label may still be the wrong label.

## Put the missing work back in the estimate

For local work, include allocated hardware cost, energy, maintenance time, and review time. If the hardware is already owned, you can show a marginal-cost view with zero new hardware spending, but label it separately from a full-cost view.

For an API workflow, include input and output usage at the quoted rate, any minimum commitments or other service charges, integration maintenance, and review time. Check whether caching, retries, or additional processing have separate billing rules in the actual provider's terms. Do not assume one provider's billing model applies to another.

Use the same currency, period, and labor valuation for both. Capacity is a separate gate: if a workflow cannot meet the agreed deadline or data boundary, its calculated cost is not enough to make it suitable.

## An intentionally made-up month

Every number in this block is an assumption chosen to explain the calculation. These are not benchmarks, market prices, measured energy consumption, or promised savings.

```python
jobs = 1000
hours = 20
watts = 80
currency_per_kwh = 0.20
labor_per_hour = 30.00
hardware_allocation = 25.00
local_maintenance_hours = 0.50
api_maintenance_hours = 0.25
review_seconds_per_job = 15

input_tokens = 600
output_tokens = 100
input_rate_per_million = 1.00
output_rate_per_million = 3.00

review = jobs * review_seconds_per_job / 3600 * labor_per_hour
energy = watts / 1000 * hours * currency_per_kwh
local = hardware_allocation + energy + local_maintenance_hours * labor_per_hour + review
api_usage = jobs * (input_tokens * input_rate_per_million +
                    output_tokens * output_rate_per_million) / 1_000_000
api = api_usage + api_maintenance_hours * labor_per_hour + review

print(f"Local: {local:.2f}; API: {api:.2f}")
# Arithmetic result for these assumptions: Local 165.32; API 133.40
```

Notice that we gave both paths the same review time. That is an assumption to test, not a courtesy we owe either model.

The common review cost here is 125 currency units. The local energy component is 0.32; the API usage component is 0.90. Those figures say nothing about your hardware or provider. They show why a token-only comparison leaves out work the team still performs.

Taxes, network charges, storage, idle energy, installation, and migration are omitted from this toy calculation. Add any that apply. Do not interpret omitted costs as free services.

## Now change one assumption

Suppose, only for this example, the API path takes ten additional seconds of review per job. That adds approximately 83.33 units to its monthly total and changes the comparison. Reverse the review-time difference and the comparison moves the other way.

Do not presume the local or hosted option needs more correction. Measure both. Track latency separately from reviewer time; waiting while you work on something else is different from being blocked at the keyboard.

For an existing local machine, compare idle power with power during the task using an appropriate measurement method. State whether your figure is incremental or total system power, and how long you measured. Hardware age and depreciation policy are accounting choices for your worksheet, not facts to infer from a product listing.

## Choose together, then leave room to change

Start with a small budget and a fixed test set. Put the endpoint and model choice behind configuration. Keep your prompts and evaluation records portable. Revisit the calculation when the workload changes, rather than choosing a permanent allegiance to a hosting model.

Cost is one part of the decision. Local control, the right to adapt the tools, data boundaries, and the ability to share a repeatable setup matter too. Check model licenses rather than treating “open weights” as shorthand for unlimited rights. Make those tradeoffs visible to the team instead of hiding them inside one impressive number.

### The therapists review the budget

*New exchange for this guide.*

**Therapist 1:** We saved four hours with AI.

**Therapist 2:** Including review?

**Therapist 1:** That’s in a different spreadsheet.

Bring the spreadsheets together. Then ask the people doing the work whether the estimate describes their day.
