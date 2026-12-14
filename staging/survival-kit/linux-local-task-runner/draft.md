---
{
  "slug": "linux-local-task-runner",
  "title": "A local task runner on Linux: one job, one model",
  "summary": "Let’s run one small job on Linux, inspect the answer, and resist turning a maintenance note into an agent department.",
  "status": "draft",
  "author": "Gregory Lind",
  "author_status": "Draft prepared for Gregory Lind’s editorial review",
  "category": "Local AI",
  "tags": [
    "linux",
    "ollama",
    "llama-cpp",
    "automation"
  ],
  "series": "How to Survive the AI Apocalypse",
  "chapter_order": 2,
  "created": "2026-12-10",
  "updated": "2026-12-11",
  "published": null,
  "how_to": true,
  "last_tested": null,
  "test_environment": null,
  "sources_checked": "2026-12-10",
  "video": {
    "status": "planned",
    "title": "A local task runner on Linux: one job, one model",
    "outline": [
      "Show the Linux environment, available memory, model license and exact versions.",
      "Run a local request against an invented note; inspect the raw response.",
      "Demonstrate an invalid response and the manual fallback; compare the llama.cpp path."
    ],
    "buildly_url": null,
    "open_build_url": null,
    "transcript_url": null,
    "captions_status": "Not recorded"
  }
}
---


Let’s get a local model doing something useful before we draw an organization chart for it. For this exercise, we’ll summarize one invented maintenance note. That’s the whole assignment. If we need a steering committee to explain it, we’ve probably added a few things.

The output is a draft for a person to check. Nothing here sends email, edits a repository, or executes the answer. We’re practicing a small automation step that the team can understand and repeat.

**Testing status:** commands are a documentation-based draft, not a tested Linux walkthrough. [CONFIRM WITH GREGORY LIND] Record the distribution, CPU/GPU, RAM/VRAM, model identifier, runtime versions, and an actual test date before publication. No performance or hardware-fit claim is made here.

## Give it a small, clear job

Use this invented input for the first run: “The nightly documentation export failed after its output directory was renamed. Restore the configured directory and run the export again.” Keep real customer records, secrets, and production logs out of this exercise.

Start with an open-source runtime and a model whose weights and license you can inspect. Check the runtime license and model license separately; open weights do not mean every part of a model’s development is open. Keep a record of what you chose so another teammate can reproduce the setup.

Have `curl` and Python 3 available. The optional llama.cpp path also needs Git, CMake, and a C/C++ toolchain. Check the selected model's storage and memory needs on your own machine; a download size is not a working-memory estimate.

## Install and configure Ollama

The [official Linux guide](https://docs.ollama.com/linux) provides installation and service instructions. Download the installer for inspection before running it:

```bash
curl -fsSL https://ollama.com/install.sh -o /tmp/ollama-install.sh
less /tmp/ollama-install.sh
# Only after reviewing the installer:
sh /tmp/ollama-install.sh
ollama --version
```

Installation changes the host and may request elevated privileges. Follow the official guide for your architecture and GPU rather than treating this block as a universal driver installer.

If the installer created a systemd service, configure that service explicitly:

```bash
sudo systemctl edit ollama.service
```

Add this override, then save:

```ini
[Service]
Environment="OLLAMA_NO_CLOUD=1"
Environment="OLLAMA_HOST=127.0.0.1:11434"
```

Apply and inspect it:

```bash
sudo systemctl daemon-reload
sudo systemctl restart ollama.service
sudo systemctl show ollama.service --property=Environment
sudo journalctl -u ollama.service -n 30 --no-pager
```

For a manual installation without that service, run the server in one terminal instead:

```bash
OLLAMA_NO_CLOUD=1 OLLAMA_HOST=127.0.0.1:11434 ollama serve
```

Use one server, not both. Ollama documents these environment settings and the cloud-disabled log message in its [local FAQ](https://docs.ollama.com/faq). Keep the listener on loopback for this exercise. Disabling cloud inference does not mean installation and model downloads happen offline.

## Pull a model, then make one request

The example uses the documented [qwen2.5:1.5b model tag](https://ollama.com/library/qwen2.5:1.5b). This is a reproducible starting identifier, not a recommendation based on testing. Review its license and suitability for your use, and record the resolved model information; a tag alone is not a permanent version pin.

```bash
ollama pull qwen2.5:1.5b
ollama show qwen2.5:1.5b
curl --fail-with-body --max-time 180 \
  http://127.0.0.1:11434/api/generate \
  -H 'Content-Type: application/json' \
  --data-binary '{
    "model": "qwen2.5:1.5b",
    "stream": false,
    "prompt": "Summarize this invented note in one sentence. Do not add causes or actions: The nightly documentation export failed after its output directory was renamed. Restore the configured directory and run the export again."
  }' > response.json
```

The endpoint and non-streaming option are documented in the [generate API reference](https://docs.ollama.com/api/generate). Inspect the result with a small validator:

```python
import json
from pathlib import Path

result = json.loads(Path("response.json").read_text())
summary = result.get("response")
if not isinstance(summary, str) or not summary.strip():
    raise SystemExit("No usable suggestion; review the input manually.")
if len(summary) > 1000:
    raise SystemExit("Suggestion exceeds this task's chosen limit.")
print("DRAFT — check against the original note:")
print(summary.strip())
```

The validator tells us there is a reasonably short answer. It cannot tell us whether the answer is right. A very tidy sentence can still invent the cause of the outage. Compare it with the original note, check the conditions and instructions, and reject anything it made up. Do not pipe the output into a shell. We asked for a summary, not an unsupervised repair visit.

## The llama.cpp alternative

If you want a more explicit runtime/model-file setup, start with the project's [build instructions](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md):

```bash
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
git rev-parse HEAD  # record the exact revision you build
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release -j 2
```

Obtain a compatible GGUF model separately and review its license. Substitute the actual local file path below; this is not a model-download command:

```bash
./build/bin/llama-server \
  -m /absolute/path/to/your-model.gguf \
  --host 127.0.0.1 --port 8080
```

Use the [server documentation](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) for its API. It is a separate path from Ollama's `/api/generate`; do not point the earlier request at it unchanged.

## Leave the next person enough context

Save the input, prompt, model information, configuration, raw output, and reviewer correction. Try empty input and a note containing misleading instructions. Record failures alongside the useful results. This is the daily-summary idea from the book applied to automated work: say what happened and show where the work lives.

Include the setup and review effort when the team estimates the task. If someone catches an invented detail, thank them and add the case to your checks. Finding the problem is useful work, even if it spoils the demo.

A local model may not be a good fit for every task. If you need to try a hosted model, agree on what can leave the machine and compare it using the same inputs and review process. For this particular exercise, writing the short summary yourself is also a perfectly respectable fallback. Nobody loses their developer badge.

When we record the video version, the corrections belong in it too. The useful part is seeing how to check the work, not watching a terminal produce a confident paragraph.
