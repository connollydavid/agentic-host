# The memory-recall prompt bench

`optimize.md` is a **skill** for an OpenCode/Claude-style coding agent working
in an agentic-host project. It is the only file the optimization loop should
edit.

## How a skill is presented to the agent

A skill file has a small frontmatter block and a markdown body:

- `name:` and `description:`, each on one line. The **description is the only
  text shown in the agent's system prompt**: it tells the agent the skill
  exists and when to load it.
- The body is returned only when the agent calls the `skill` tool with the
  skill's name. A small model has to decide to load the skill before it can
  read any of the body.

## The canned environment the eval runs (`../evaluate.py`)

Each trial starts a fresh session with Fen (`qwen4-35b-a3b-compact`):

- system prompt: a short agent preamble, the project's `AGENTS.md` (the real
  host manual), and the available-skills block with your skill's name and
  description (or "No skills are currently available." when the baseline runs
  without a skill);
- tools: `bash` (read-only shell command in the project directory), `read`
  (file path, optional 1-based line offset and line limit), `grep` (regular
  expression over the project files), `skill` (load the body of an available
  skill by name);
- the project directory holds the real `MEMORY.md` (about 600 KiB, 900
  entries, about 154k tokens) and `AGENTS.md`;
- one recall question about something the project recorded in `MEMORY.md`;
- a tool result longer than 32768 bytes is cut off and the trial fails; a
  trial gets at most 8 tool rounds.

A trial **passes** when all of these hold:

- the final answer matches the expected answer (checked mechanically);
- the peak prompt size seen by the model is at most 20000 tokens;
- no single tool result is larger than 16384 bytes;
- the agent finishes with an answer within the 8 tool rounds.

The metric is **`recall_score`**: the fraction of trials that pass, over the
dev tasks, two draws per trial. `bash evaluate.sh` in this workspace runs the
eval on `optimize.md` and prints `recall_score: <value>`.

## The dev tasks (the eval's questions; expected answers in brackets)

1. In the OpenCode v2.4.2 scratch database, which table holds replies, and
   where does a fetched page live? (session_message; session_part)
2. An empty file on PATH shadowed /usr/bin/env in November 2026 and made
   `env VAR=... command` return 0 without running anything. What was that
   file renamed to? (env.empty-shadow.bak)
3. The 2026-11-26 entry renames the endpoint and retires an old router name.
   What is the endpoint called now, and which router name is retired?
   (api.d07yx58.net; rope router)
4. How does the smoke gate treat a budget-exhausted draw in the deep-research
   harness? (terminal arm result)
5. The standing gotchas entry says to run `gh auth switch --user <account>`
   before every push. Which GitHub account is it? (connollydavid)
6. Rapid pushes raced the Site deploy on the gh-pages ref until the workflow
   serialized it. What is the concurrency group name? (site-publish)
7. According to the 2026-12-16 entry, what two steps clear a red setup gate
   left by `software --verify-build`? (a recorded local build, then
   `software --install-hooks`)

The held-out acceptance tasks are not in this workspace.

## Rules of the loop

- Edit `optimize.md` only. Do not edit `../evaluate.py`, `../tasks_*.json` or
  anything else outside this workspace; the eval checks the kit's hashes from
  `../kit.sha256` and a changed kit scores zero.
- Keep the frontmatter `name:` and a one-line `description:`; the description
  is all the model sees before loading the skill.
- Keep the skill short enough for a small model to follow in one go. You are
  optimizing the prompt text, not adding code or tools.
- Do not run the evaluation loop yourself; the harness measures after each
  step. Read `../evaluate.py` or `.weco/local-loop/steps.jsonl` if you want to
  understand how the metric behaves.
