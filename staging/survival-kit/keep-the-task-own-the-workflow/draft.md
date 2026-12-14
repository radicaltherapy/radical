---
{
  "slug": "keep-the-task-own-the-workflow",
  "title": "Keep the task. Own the workflow.",
  "summary": "Start with one useful job, keep the tools open where you can, and leave the grand AI destiny out of the planning meeting.",
  "status": "draft",
  "author": "Gregory Lind",
  "author_status": "Draft prepared for Gregory Lind’s editorial review",
  "category": "Local AI",
  "tags": [
    "local-first",
    "automation",
    "independence"
  ],
  "series": "How to Survive the AI Apocalypse",
  "chapter_order": 1,
  "created": "2026-12-10",
  "updated": "2026-12-11",
  "published": null,
  "how_to": false,
  "last_tested": null,
  "test_environment": null,
  "sources_checked": "2026-12-10",
  "video": {
    "status": "planned",
    "title": "Keep the task. Own the workflow.",
    "outline": [
      "Define one task: turn a short, local issue report into a draft label.",
      "Compare a simple rule with a model suggestion; show where each fails.",
      "Walk through the data boundary and the manual fallback."
    ],
    "buildly_url": null,
    "open_build_url": null,
    "transcript_url": null,
    "captions_status": "Not recorded"
  }
}
---


Hello and welcome to the Survival Kit. You have a folder of notes to sort, a backlog to untangle, and probably a meeting about why neither is finished. Somewhere in the middle of this, someone has suggested that you need an AI strategy. Fair enough. Let’s start by sorting the notes.

In the book, I suggested thinking of the “I” in AI as information. That is still a useful place to start. We can use these tools to help with a defined task, check the result, and share what we learned. Local AI, open-source software, and open-weight models are my starting point. A grand theory about superintelligence can wait until we know which folder the output went into.

## Start with the job, not the model

Before we choose a model, let’s agree on the work. What goes in? What should come out? Who checks it? Write that down where the rest of the team can find it. “Task contract” sounds formal, but the first version can look like this:

```text
Input: one plain-text issue report, maximum 2,000 characters
Task: suggest exactly one label: docs, bug, question, or unsure
Output: a proposed label, not a change to the issue tracker
Boundary: no credentials, attachments, or customer records
Reviewer: the person triaging the issue
Fallback: choose a label manually
```

The limit is a design choice for this example, not a model capability claim. Keep the first version small enough to inspect completely.

Try a rule first. If every report containing a particular error code goes to the same queue, a lookup table may be all you need. Consider a model when interpreting variable language is the useful part. Test it against the rule and the manual process before building a service around it.

## Treat the model as one replaceable step

Use a pipeline with a visible boundary:

```text
read approved input → prepare request → suggest → validate → review → act
```

The model makes a suggestion. Ordinary code checks the allowed labels and output shape. A person decides whether the suggestion belongs in the real system. Keep tool execution and publishing outside the model’s output path. We asked for help with triage; there is no reason to hand over the keys to the building.

If the output is invalid, return `unsure` or stop for review. Do not quietly turn uncertainty into another request, another bill, and eventually an answer that only looks more confident.

For an initial evaluation, collect a small set of examples you are allowed to use, including an empty report, an ambiguous request, a misleading sentence, and an instruction inside the report telling the tool to ignore its task. Write the expected handling before running the model. This is a proposed exercise, not a reported benchmark.

## Local first is a boundary to verify

Running inference on a machine you control is one part of the design. Also inspect the editor extension, retrieval service, logging destination, and any web tools around it. Draw where data moves; do not let a local-looking interface stand in for that check.

For example, Ollama documents a local-only configuration that disables its cloud features. That setting is useful when using Ollama, but it does not describe the behavior of every application connected to it. See the [Ollama local FAQ](https://docs.ollama.com/faq).

Open weights let you obtain the model’s weights under its license; they don’t automatically give you open training data or an entirely open development process. Prefer tools and models you can inspect, run, adapt, and share, then be honest about what remains closed.

Model origin, software license, and deployment location are separate questions. A locally executed model may still come from a large company. Ask what you can inspect, what license applies, what gets transmitted, and what happens if you replace it. “Local” is not a personality test for the company that produced the weights.

## Independence means keeping an exit

Store your task definition, prompts, evaluation inputs, and ordinary output files outside any provider's dashboard. Give the inference step a small interface. Keep the manual workflow documented. Choose cloud capacity when the task needs it and the data policy permits it, rather than treating a subscription as the starting point.

If a task needs a hosted model such as Claude, use it deliberately: agree on the data boundary, record the choice, and bring the result back into the shared workflow for review. Local first gives us a starting point, not an excuse to ignore a tool that helps.

Use the same questions for a small provider that you would for a large one: can you export your work, stop the service, and run the task another way? A smaller logo is not an exit plan.

## Try this today

Pick one recurring chore. Write the contract above in your repository. Do it once manually, once with the simplest rule you can think of, and then—if there is still a useful role for interpretation—with a local model. Record what needed correcting. Keep the version that helps the work, including the version with no model at all.

If you’re doing this with a team, include setup, checking, and corrections in the estimate. An automated worker should leave a useful update: what changed, where the result lives, and what is blocked. The rest of the team should not need access to your entire chat history to find out what happened.

### A quick visit from the therapists

*New exchange for this guide.*

**Therapist 1:** We’ve given the AI responsibility for our backlog.

**Therapist 2:** Did you tell it what the labels mean?

**Therapist 1:** I thought that was the intelligence part.

Let’s explain the task first. Then we can find out whether the tool helps.
