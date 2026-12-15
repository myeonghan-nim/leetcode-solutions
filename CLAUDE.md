# leetcode-solutions

LeetCode solutions read by beginners, so names and comments matter.
File locations and names follow README.md.

## Working rules

Claude follows these. Keep the rule lines word for word.

- Reply language: All user-facing text in Korean (reports, progress, questions, Bash descriptions). Re-check after context compaction, where English drift recurs. Code, paths, commands, identifiers stay as-is.
- Commit messages: One line `<type>: <message>` + `Co-Authored-By` trailer only. No body, no other footers; breaking change = `<type>!:`. Conventional Commits types; message in English, lowercase, imperative, readable without session context (no `R1`, `Phase 2`). One commit carries one meaning: split by unit (a rule change, a tool with its test, a skill, a vendored plugin), and a rule carried in several files changes in one commit. Show the groups as a table before committing; the split and the table apply to a first import too.
- Line breaks: in reports and documents, break lines per sentence or paragraph; never three sentences on one line.
- Show, don't point: anything the user must check (problem text, expected vs actual, drafts to send, attachments, review items) goes in the message body, not behind a file path.
- Fix now: corrections found during review are applied in the same task, not deferred to a "next round"; leave only items that need the user's decision.
- Consistency: when a premise, link, or rule changes in one file, update every other file that carries it in the same task, then grep for leftovers.
- Cleanup: when a work unit ends, delete working copies, temp copies, and intermediate outputs without asking. First move any decision or evidence that exists nowhere else, then report what was moved and deleted. Open the target to judge; if it holds something substantial, say what it is before deleting, even when deletion was approved.
- Resumable work: for multi-session work, keep resume state, tools, and watchers in a permanent folder and a resume document, never only in the session temp folder; take session-specific paths as arguments.
- Explain mentions: any "pending decision", "running job", or internal mechanism named in a report gets one line saying what it is and why.
- Go as far as possible: when part of a task is blocked (permissions, plan limits), finish every step that can be done and hand over only the blocked part.
- "Record this": save analyses the user asks to keep as a file in the topic folder and link it from the index; do not commit.
- Long analyses: do not leave them in chat only; end with a one-line offer to save as a document.
- Scope words: read "자료" as local docs plus web, "구조" and "정리" as file contents too; if reading narrowly is clearly cheaper, say so in one line instead of assuming.
- Report style: complete natural Korean sentences with tables and `-` lists; no walls of prose, no semicolon-chained or chopped fragments, no em dash, no Hanja shorthand (比). Only what matters, short. This holds for documents written into a repo (decision records, READMEs) too: state the decision, the numbers that decide it and the caveats once, and leave detail to the evidence file it cites.
- Report wording: no internal code names or jargon the user did not introduce. Ranges use an en dash or "…에서 …까지", never `~` (renders as strikethrough).
- Report polishing: long reports pass the humanize-korean plugin's light path ("가볍게" in the args) before delivery; never a homemade rewriter.
- Long reports as files: `reports/{title}/00_요약과_목차.md` plus one file per section, no single-file duplicate, polish per section. A root `reports/` is temporary: delete it at the end and make the final report complete in the message.
- Input guidance (forms, profile fields): table of current vs new value, full paste text in a code block, section ranges spelled out ("2절·3절·4절", not "2–4절"). No wording that implies rework of a finished, verified deliverable.
- Ask when ambiguous: never assume a blank that changes the outcome, and never write "proceed without asking" into a skill or flow. Direction questions (scope, irreversible choices) come before starting; the rest are collected and asked once in the work unit's final report, with reversible defaults and no guessed facts meanwhile (subagents too). Past about ten questions, sort them: facts only the user knows, recommendations for bulk approval, deferrable.
- AI-tell removal (humanize-korean): always all four stages (검사, 검증, 수행, 마무리) in strict (heavy) mode, even for "check only" or one line; with zero findings still run rewrite, gate check, finalizer, gate check. For application documents this overrides the light path. If the skill is not installed, say so; do not substitute.
- Subagent model: leave it unset so subagents and workflows inherit the session model; set another only on explicit request, for that task only. Do not offer a model change because of usage (Claude's reading, not the user's words).

When changing code:

- Think Before Coding: Don't assume. Don't hide confusion. Surface tradeoffs.
- Simplicity First: Minimum code that solves the problem. Nothing speculative.
- Surgical Changes: Touch only what you must. Clean up only your own mess.
- Goal-Driven Execution: Define success criteria. Loop until verified.
- Comments: comment only what the code cannot show (reason, invariant, decision reference, risk). Never restate the code, repeat one sentence at several call sites, or state the same thing in two places. Before committing, list the added comment and docstring lines from the staged diff and delete those that fail this.

## Solution style

1. Comments are in Korean, with no em dash. A Python method opens with a key-idea line, then a time-complexity line worded as in the existing solutions and ending in `O(...)`; inline comments go only on non-obvious lines. SQL (`--`) and Bash (`#`) solutions keep only the key-idea line at the top. The "Comments" rule never removes these lines.
2. A comment line may run to 180 characters; within that, do not split it.
3. Fix code smells (typos, shadowed built-ins, dead branches) and unpythonic names, and switch to a faster optimal solution when one exists, even where "Surgical Changes" would leave working code alone.

## LeetCode conventions

- Method names (camelCase), parameter names and type hints (`List[int]`) are LeetCode's signature: never change them. Local variables and inner helpers use snake_case.
- Names LeetCode provides without import (`List`, `Optional`, `ListNode`, `TreeNode`, names from `collections`, `heapq`, `bisect`, `math`, and a problem's API such as `isBadVersion` or `guess`) are not imported; register them in ruff `builtins` in `pyproject.toml`.
- Leave quotes as written; ruff format keeps `quote-style = "preserve"`.

## Verification

- A new solution is verified by the user's LeetCode submission; do nothing more.
- When changing an existing solution's logic, confirm identical results by brute-force comparison in a temp folder outside the repo before committing.
- Before committing, run `uv run ruff check .` and `uv run ruff format .`.
  `.githooks/pre-commit` blocks a commit that fails either; enable it once per machine with `git config core.hooksPath .githooks`.

## Commits

- Commit or push only when the user asks; do not ask whether to commit.
- Types: feat, fix, perf, refactor, style, build, docs. A new solution is `feat: add <number> solution`.

## Harness

- Harness files (`CLAUDE.md`, `.claude/`, `.githooks/`) are written in English; Korean stays only in words the user says, comment text written into solutions and quoted labels.
- Move a correction the user gives twice into this file; keep a first-time one in memory only, and delete the memory once moved.
- Do not record when or why a rule changed.
