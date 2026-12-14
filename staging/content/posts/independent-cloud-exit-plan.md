---
{
  "slug": "independent-cloud-exit-plan",
  "title": "Independent cloud: choose a task host, keep an exit",
  "summary": "When the task outgrows your machine, move what needs moving—and make sure the team knows how to bring it back.",
  "status": "draft",
  "author": "Gregory Lind",
  "author_status": "Draft prepared for Gregory Lind’s editorial review",
  "category": "Independent Cloud",
  "tags": [
    "cloud",
    "portability",
    "migration"
  ],
  "series": "How to Survive the AI Apocalypse",
  "chapter_order": 4,
  "created": "2026-12-10",
  "updated": "2026-12-11",
  "published": null,
  "how_to": true,
  "last_tested": null,
  "test_environment": null,
  "sources_checked": "2026-12-10",
  "video": {
    "status": "planned",
    "title": "Independent cloud: choose a task host, keep an exit",
    "outline": [
      "Show the task boundary and identify what actually needs to leave the local machine.",
      "Compare a VM, hosted inference and GPU capacity without ranking by promotional claims.",
      "Demonstrate endpoint switching on synthetic inputs, then rehearse rollback."
    ],
    "buildly_url": null,
    "open_build_url": null,
    "transcript_url": null,
    "captions_status": "Not recorded"
  }
}
---


Local first is a good starting point. It can also lead to a perfectly reasonable question: what happens when the team needs a shared service, more memory, or a machine that isn’t going to leave with someone’s laptop at five o’clock?

We can rent the capacity we need. There is no prize for keeping a useful service under a desk until somebody unplugs it to charge their phone. The important part is keeping the task, the data, and the decisions understandable to the team.

“Independent cloud” is used here as a working shortlist outside AWS, Azure, and Google Cloud—not a certification of ownership, privacy, ethics, or freedom from every corporate dependency. Smaller providers still need scrutiny.

**Testing status:** this is a proposed migration procedure. No provider deployment or cross-provider benchmark was performed for this draft. [CONFIRM WITH GREGORY LIND] Add the tested region, service, runtime, and restore results before publication.

## First decide what needs to move

Start with the smallest missing piece. An ordinary task queue may need a modest server. Running model inference yourself is a different job from calling a hosted model. Keep open-source tools and appropriately licensed open-weight models in the picture where they fit; a move to rented hardware doesn’t have to mean handing over the whole workflow.

| Provider | Documented offering to inspect | Why consider it for this task? | What to establish before choosing |
| --- | --- | --- | --- |
| Hetzner | Cloud servers with shared or dedicated vCPU options | An ordinary Linux worker or queue may be the only remote component you need | Required memory, storage, network limits, region and measured task latency |
| Scaleway | Generative APIs | A hosted inference endpoint may fit a bounded language task without operating a model server | Exact available model, data handling, billing, limits and migration compatibility |
| OVHcloud | Public Cloud GPU instances | A candidate when you need to operate a runtime with GPU capacity | Available hardware/region, quota, total running cost and operational responsibility |

These are candidates to evaluate, not endorsements or a “best provider” ranking. The offering descriptions come from [Hetzner Cloud](https://www.hetzner.com/cloud/), [Scaleway's Generative APIs documentation](https://www.scaleway.com/en/docs/generative-apis/), and [OVHcloud's GPU page](https://www.ovhcloud.com/en/public-cloud/gpu/). Check their current details at selection time. No current prices or availability are asserted here.

## Move one task before packing the whole office

Choose a read-only or draft-producing workload first. A service that suggests issue labels is a better rehearsal than one that can send customer messages. Define the input, output, accepted-result rule, timeout, and manual fallback. Remove provider-specific response details at your own adapter boundary.

A tiny configuration record can make the distinction visible:

```text
TASK_ENDPOINT=<new endpoint>
TASK_MODEL=<model supported by that endpoint>
TASK_TIMEOUT_SECONDS=60
TASK_MODE=draft
# Obtain credentials from the runtime's secret mechanism, not this file.
```

This is a design sketch, not a promise that every service speaks the same language. Two services accepting similar JSON can still differ in request fields, authentication, output shape, and behavior. Write adapters and test them against the task you agreed on. Renaming an environment variable is a satisfying start, but it isn’t the entire migration.

## Inventory the dependencies you would otherwise forget

List the inference runtime, model files and licenses, data storage, queue, identity system, logs, scheduled jobs, secrets, and DNS. For each, write “move,” “keep,” or “replace,” with a named owner. If you cannot describe how to export and restore the data, stop calling the migration simple.

If a hosted model such as Claude is the right tool for part of the work, make that a visible decision too. Agree on allowed inputs, review, cost, and fallback. The team should know which steps run locally and which leave its environment.

For the first rehearsal, use synthetic or explicitly approved inputs. Do not copy production prompts and documents to a new provider just because the test endpoint is ready. Decide who can access logs, how long they persist, and how the worker handles an unavailable endpoint.

## Rehearse the change

1. Deploy the smallest worker you need. Keep the task definition and configuration in version control, with secrets excluded.
2. Restore a copy of the required data into an isolated test environment. Verify the restore by using it, not by checking that a file exists.
3. Replay the agreed evaluation set. Compare accepted results, corrections, latency, timeouts, and total cost using the same method as the local workflow.
4. Exercise failure: wrong credentials, unavailable endpoint, invalid output, interrupted request. Confirm that it stops or falls back without silently publishing anything.
5. Rehearse switching back to the old endpoint. Keep a rollback record and decide who can authorize the cutover.

Only then route a small, approved portion of work to the new service. For jobs with side effects, design duplicate detection and idempotency before replaying them. A retry should not mean two invoices or two emails.

## Tell the team where we landed

Do not cancel the previous service until acceptance checks pass and rollback is no longer needed. After cutover, revoke obsolete credentials, review retained data, and remove unused resources according to your retention requirements.

Leave a short event log: what moved, why, who checked it, and how to switch back. In the book, course corrections are meant to be visible. A new endpoint is a course correction the next person on call deserves to know about.

Budget time for setup, testing, and handoffs rather than estimating only the upload. Invite the people who will maintain the service to review the plan before the move. They may have a few useful questions, such as “Where is the backup?”

A smaller provider’s logo doesn’t make a system open or independent. Keep the task definition, exports, and review records portable; check the licenses and document the parts you cannot inspect. Then the next move can be a team decision instead of an archaeological expedition through someone’s dashboard.
