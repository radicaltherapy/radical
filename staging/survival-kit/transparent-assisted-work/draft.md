---
{
  "slug": "transparent-assisted-work",
  "title": "Radical transparency for assisted work",
  "summary": "Give AI workers visible tasks and handoffs, count review in the plan, and keep the people on the team informed.",
  "status": "draft",
  "author": "Gregory Lind",
  "author_status": "Draft prepared for Gregory Lind’s editorial review",
  "category": "Team Practices",
  "tags": [
    "code-review",
    "team-practices",
    "field-notes"
  ],
  "series": "How to Survive the AI Apocalypse",
  "chapter_order": 5,
  "created": "2026-12-10",
  "updated": "2026-12-11",
  "published": null,
  "how_to": false,
  "last_tested": null,
  "test_environment": null,
  "sources_checked": "2026-12-10",
  "video": {
    "status": "planned",
    "title": "Radical transparency for assisted work",
    "outline": [
      "Walk through an invented pull request with a model-assisted draft.",
      "Show a failing acceptance test and the human correction.",
      "Discuss a short retrospective and link the written review template."
    ],
    "buildly_url": null,
    "open_build_url": null,
    "transcript_url": null,
    "captions_status": "Not recorded"
  }
}
---


The AI finished the task. Excellent. Where is the change, what did it check, and who needs to look at it next?

Those are ordinary team questions. They don’t become less important because the first draft came from a model. If the answer is buried in one person’s chat window, the rest of the team is still waiting for the handoff.

Radical transparency means giving people the context to understand the work and help each other. We can include agentic AI workers in planning and estimation without pretending they are people. Give the worker a bounded task, a place to report progress, and a human owner. It can participate in the workflow without needing a birthday card.

In *Radical Therapy for Software Teams*, I separate the standup from the daily summary. The standup focuses on what’s next and what is blocked. The summary tells us what happened and where to find the work. Apply that distinction to automated tasks too. The template below is a new practice for this guide, building on those ideas rather than quoting the book.

## Give the next person a useful handoff

For a change that used a model, give the reviewer enough information to understand it. Explain what the tool proposed, what you kept, and what you changed. A twenty-page transcript doesn’t become a useful handoff just because it contains everything. Help the next person find the part that matters.

Use this as a starting pull-request section:

```markdown
## Task and boundary
- Requested change:
- Acceptance criteria:
- Human owner and next handoff:
- Setup, execution, review, and rework estimate:
- Blockers or dependencies:
- Files or data the tool could access:
- Actions the tool was allowed to take:

## Assistance used
- Runtime/model/version, or no model:
- Local or remote execution:
- What the tool proposed:
- What I changed or rejected:

## Evidence and responsibility
- Checks run and actual results:
- Behavior checked manually:
- Known uncertainty:
- Reviewer needed for:
- Rollback plan:
```

Do not put secrets, customer records, or a private conversation into the PR to demonstrate transparency. Use approved references or a redacted task record. The aim is to explain the work to the people responsible for it, not distribute every input indiscriminately.

## Review the work and help the person

Take an illustrative request: “Add a parser for a configuration file.” Before asking any tool for implementation, agree on valid inputs, invalid inputs, and what failure should look like. Ask the tool for a draft or test suggestions within that boundary.

The developer then explains the code path, checks edge cases, and records the checks actually run. If a generated test passes, ask whether it tests the requirement or simply repeats the implementation's assumptions. If the change introduces a dependency, inspect that dependency and why it is needed.

Positive feedback is useful here. Tell the author what worked and help them fix what didn’t: “The error messages make this easier to debug. We still accept a missing project name, though, and the requirement says that should fail. Let’s add that case.” You can be clear about a mistake without turning the review into a trial.

Count the reviewer’s time as part of the task. If someone catches a problem before it reaches users, that is a contribution to the project, not a delay caused by insufficient enthusiasm for AI.

## Use a short team exercise

Bring a small, non-sensitive sample change to a kata. Have one person implement a straightforward version and another use bounded assistance. Let both explain the result with the same template. Compare the work that remains: understanding, corrections, tests, and review.

This is a proposed exercise, not evidence that either approach is faster. Do not turn the comparison into a quota for model use. If the simple implementation is clearer, keep it. If assistance helps draft test cases, keep that narrower role.

At the retrospective, ask three questions: What did the tool help with? What did a person need to catch? What boundary should change next time? Record one action with an owner rather than generating an impressive report nobody plans to read.

## Start open and local, keep people responsible

Start with open-source tools and a local open-weight model where they fit. Check what the licenses allow and what remains closed; open weights alone don’t make the full training process open. Keep task definitions, evaluation examples, and reusable improvements available to the team, and share them more widely where you have permission.

When a hosted model such as Claude helps with a task, agree on what data can leave the environment and record that choice in the handoff. The review process should stay visible whichever tool produced the draft.

Assign responsibility for the change to a person. Require an appropriate review before writes to protected systems, releases, or customer communications. Treat “the model said so” as a description of where a suggestion came from, not evidence that it is correct.

Make room for someone to say that a tool is not helping their task. Independence includes the option to use a debugger, a script, or a conversation with a teammate.

## Keep learning in the open

Use the [Teams practices](../../teams/) to connect these exercises with constructive pull requests, katas, and retrospectives. Find collaborators through [CollabHub](https://collab.buildly.io/) and open-source work at [Open Build](https://www.open.build/). Gregory Lind is involved in Buildly, CollabHub Forge, and ProductLabs.app; these ecosystem links are disclosed relationships, not independent endorsements.

For a small team, one shared issue and a named reviewer may be enough. Across larger teams, add explicit dependency owners and handoff checkpoints. Scale the coordination to the work; don’t make five people fill out a form designed for five hundred.

The future video can show the review, including the correction and the thank-you to the person who caught it. Keep the written template available alongside it. We’re trying to help people work together, and watching an entire video should not be a prerequisite for finding the checklist.
