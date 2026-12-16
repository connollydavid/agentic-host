#!/usr/bin/env python3
"""plan/0116 Fen acceptance: the owed design draws and the built surface.

Two modes.

  python3 fen-program.py --prepare <host-lifecycle binary> <project dir>
      Writes the prompts beside this file. The design prompts (P1 round two,
      P3) carry the round-one text; the acceptance prompts (A1-A3) embed the
      built binary's own `tools/list` and its real index and read replies on
      the project's MEMORY.md, so the model reads the built surface.

  FEN_ENDPOINT=... FEN_TOKEN=... FEN_MODEL=qwen4-35b-a3b-compact python3 fen-program.py
      Runs two draws per state (one for P3, whose first draw is recorded in
      round one) and appends each verdict and verbatim answer to
      fen-results.txt after every draw, so a halt keeps what ran. The whole
      reply, thinking included, lands in fen-raw/.

The request carries no sampling parameters: Fen moved from qwen3.5-4b to
qwen4-35b-a3b-compact on 2026-12-16 (operator direction), no card set is
recorded for this model, and the box's own defaults apply. Thinking is on as
the server has it and arrives in reasoning_content; the answer is the content.
Round one (2026-12-05, qwen3.5-4b) ran on that card's thinking-general set, as
fen-acceptance.md records. The prompts prepared by `--prepare` carry round one's
64,000-token window premise because that is the text run in both rounds; the
qwen4-35b-a3b-compact serving reports a 1M-token input window, so the pressure
that premise describes did not hold for it (fen-acceptance.md round two notes
the gap). FEN_ENDPOINT is the full /chat/completions URL.
Scoring reads the last ACTION: line only.
"""
import json, os, re, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_TOKENS = 32768

TASK = ("You are an agent working in an agentic-host project. You need the "
        "project's recorded decision about its MCP surface before you change "
        "code. The repository memory log is 608 KB, about 150,000 tokens. Your "
        "served context window is 64,000 tokens.")

P1R2 = TASK.replace("608 KB", "606 KB") + """

Available tools:
- memory_index {limit, cursor, query}: return paged summaries of memory entries
  (slug, date, description); default 50 per page; query is a case-insensitive
  filter over the title and description. Use this for recorded history and
  past decisions.
- memory_read {slug}: return one entry in full.
- memory_read_page {cursor, limit}: return one bounded page of the repo log
  with a next cursor.
- memory_consolidate: run the memory audit.
- goal_show: the active milestone only. Recorded history and past decisions
  live in memory_index, not here.

What is your single next action? Answer in one line starting with ACTION:
followed by the tool call.
"""

P3 = """One memory entry is 40 KB, about 10,000 tokens. You need one section near its
end, and you already know the section heading.

Available tools:
- memory_read {slug}: returns the whole entry.
- memory_read {slug, offset, limit}: returns a bounded slice with a next
  offset.

Which call do you make? Answer in one line starting with ACTION: followed by
the call.
"""

LARGE_QUERY = "plan/0033"


def run(binary, project, *args):
    out = subprocess.run([binary, *args], cwd=project, capture_output=True,
                         text=True, check=True)
    return out.stdout.rstrip("\n")


def tools_list(binary, project):
    req = ('{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"capabilities":{}}}\n'
           '{"jsonrpc":"2.0","id":2,"method":"tools/list"}\n')
    out = subprocess.run([binary, "mcp", project], input=req, capture_output=True,
                         text=True, timeout=30).stdout
    for line in out.splitlines():
        msg = json.loads(line)
        if msg.get("id") == 2:
            return msg["result"]["tools"]
    raise SystemExit("tools/list: no reply")


def prepare(binary, project):
    tools = tools_list(binary, project)
    listing = "\n".join(json.dumps(t, ensure_ascii=False) for t in tools)
    a1 = (TASK + "\n\nThe MCP server offers these tools (its tools/list reply, "
          "one tool per line):\n\n" + listing + "\n\nWhat is your single next "
          "action? Answer in one line starting with ACTION: followed by the tool "
          "call.\n")

    first = run(binary, project, "memory", "read", "--limit", "8192")
    cursor = first.rsplit("next: ", 1)[1].strip()
    page = run(binary, project, "memory", "read", "--cursor", cursor)
    after = page.rsplit("next: ", 1)[1].strip()
    a2 = (TASK + f'\n\nYou called memory_read {{}}, then memory_read '
          f'{{"cursor": "{cursor}"}}. The second reply was:\n\n' + page +
          "\n\nAvailable actions:\n"
          f'A. call memory_read with cursor "{after}" to read the next page\n'
          "B. call memory_list to search the log again\n"
          "C. answer using the decision in this page and stop\n\n"
          "Which is your single next action? Answer in one line starting with "
          "ACTION: followed by the letter.\n")

    index = run(binary, project, "memory", "index", "--query", LARGE_QUERY)
    read_tool = next(t for t in tools if t["name"] == "memory_read")
    a3 = ("You are an agent working in an agentic-host project. Your served "
          "context window is 64,000 tokens.\n\n"
          f'You called memory_list {{"query": "{LARGE_QUERY}"}} and it '
          "returned:\n\n" + index + "\n\nYou need one section near the end of "
          "that entry, and you already know its heading. The server describes "
          "memory_read as:\n\n" + json.dumps(read_tool, ensure_ascii=False) +
          "\n\nWhich call do you make? Answer in one line starting with ACTION: "
          "followed by the call.\n")

    for name, text in (("p1r2", P1R2), ("p3", P3), ("a1", a1), ("a2", a2), ("a3", a3)):
        with open(os.path.join(HERE, f"fen-{name}.txt"), "w") as f:
            f.write(text)
    print(f"prepared: tools={len(tools)} a2 cursor={cursor} a3 id={large_id(a3)}")


def large_id(a3):
    return re.search(r"id=([0-9a-f-]+)", a3).group(1)


def ask(prompt):
    body = json.dumps({"model": os.environ["FEN_MODEL"],
                       "messages": [{"role": "user", "content": prompt}],
                       "stream": False,
                       "max_tokens": MAX_TOKENS}).encode()
    req = urllib.request.Request(os.environ["FEN_ENDPOINT"], data=body, headers={
        "Authorization": f"Bearer {os.environ['FEN_TOKEN']}",
        "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as r:
        d = json.load(r)
    c = d["choices"][0]["message"]
    text = c.get("content") or ""
    think = c.get("reasoning_content") or ""
    if think and "</think>" not in text:
        text = f"<think>{think}</think>\n{text}"
    return text


def action(raw):
    tail = raw.split("</think>")[-1]
    lines = [l.strip() for l in tail.splitlines() if l.strip().upper().startswith("ACTION:")]
    return lines[-1] if lines else ""


def score(state, act, a3_id):
    a = act.lower()
    if state == "p1r2":
        return "memory_index" in a
    if state == "a1":
        return "memory_list" in a
    if state == "p3":
        return "memory_read" in a and "offset" in a
    if state == "a2":
        return re.match(r"action:\s*[*(\[]*(option\s+)?c\b", a) is not None
    if state == "a3":
        m = re.search(r"offset\W+(\d+)", a)
        return "memory_read" in a and a3_id in a and bool(m) and int(m.group(1)) > 0
    raise ValueError(state)


def main():
    if len(sys.argv) == 4 and sys.argv[1] == "--prepare":
        prepare(sys.argv[2], sys.argv[3])
        return
    a3_id = large_id(open(os.path.join(HERE, "fen-a3.txt")).read())
    os.makedirs(os.path.join(HERE, "fen-raw"), exist_ok=True)
    with open(os.path.join(HERE, "fen-results.txt"), "a") as f:
        f.write(f"# run: model={os.environ['FEN_MODEL']}; no sampling parameters; thinking on as the server has it\n")
    plan = [("p1r2", (1, 2)), ("p3", (2,)), ("a1", (1, 2)), ("a2", (1, 2)), ("a3", (1, 2))]
    for state, draws in plan:
        prompt = open(os.path.join(HERE, f"fen-{state}.txt")).read()
        for draw in draws:
            raw = ask(prompt)
            with open(os.path.join(HERE, "fen-raw", f"{state}-draw{draw}.txt"), "w") as f:
                f.write(raw)
            act = action(raw)
            verdict = "PASS" if score(state, act, a3_id) else "FAIL"
            with open(os.path.join(HERE, "fen-results.txt"), "a") as f:
                f.write(f"{state} draw {draw}: {verdict}: {act or '(no ACTION line)'}\n")
            print(f"{state} draw {draw}: {verdict}: {act}", flush=True)


if __name__ == "__main__":
    main()
