# leetcode-solutions

LeetCode solutions read by beginners: names and comments matter.
File locations and names: `README.md`.

## Working rules

Rule lines: change only with user approval; never reword in passing.

- Simpler approach available: say so before implementing.
- Edits: only what the request needs; adjacent code, comments, formatting untouched; existing style.
- Dead code: remove own orphans only; mention unrelated, no deletion.
- Comments: only what code cannot show (reason, invariant, decision reference, risk); no restating code, no repetition across places. Before committing: list comment and docstring lines added in the staged diff, delete failures.
- Corrections found in review: same task, no "next round"; leave only user decisions.
- Changed premise, link or rule: update every file carrying it in the same task, then grep for leftovers.
- Cleanup at work unit end, without asking: delete working copies, temp copies, intermediate outputs. First open each target; move decisions or evidence existing nowhere else; substantial content: say what before deleting, even when deletion approved. Then report moved and deleted.
- Multi-session work: resume state, tools, watchers in a permanent folder with a resume document, never only in session temp; session-specific paths as arguments.
- Partly blocked task (permissions, plan limits): finish every possible step, hand over only the blocked part.
- Scope words: "자료" = local docs plus web; "구조", "정리" = file contents too. Narrow reading clearly cheaper: say so in one line, no assuming.
- Blanks that change the outcome: never assume; never write "proceed without asking" into a skill or flow. Direction questions (scope, irreversible choices): before starting. Others: collect, ask once in the final report; meanwhile reversible defaults, no guessed facts (subagents too). Past about ten: sort into user-only facts, bulk-approval recommendations, deferrable.
- Subagent model: unset, inherits session model; other only on explicit request, for that task only. No model-change offers because of usage.

## Solution style

1. Solution comments in Korean, no em dash.
   - Python method, TypeScript function: key-idea line first, then a time-complexity line worded as in the existing solutions, ending in `O(...)`. Inline comments: non-obvious lines only.
   - SQL (`--`), Bash (`#`): key-idea line at the top only.
   - Design class (`MyStack`, `NumArray`): both lines at class level; a method gets its own two only when complex.
   - The Comments rule never removes these lines.
2. Comment line: up to 180 characters; no splitting within that.
3. Code smells (typos, shadowed built-ins, dead branches), unpythonic names: fix. Faster optimal solution exists: switch. Both override the Edits and Dead code rules, even for working code.

## LeetCode conventions

- Method names (camelCase), parameter names, type hints (`List[int]`): LeetCode's signature, never changed. Local variables, inner helpers: snake_case; uppercase local constants (`MOD`, `INF`) allowed.
- Names LeetCode provides without import (`List`, `Optional`, `ListNode`, `TreeNode`, names from `collections`, `heapq`, `bisect`, `math`, a problem's API such as `isBadVersion`, `guess`): no import; register in ruff `builtins` in `pyproject.toml`.
- Quotes: leave as written.

## Verification

- New solution: verified by the user's LeetCode submission; nothing more to do.
- Existing solution's logic changed: before committing, confirm identical results by brute-force comparison in a temp folder outside the repo.
- Before committing: `uv run ruff check .` and `uv run ruff format .`. `.githooks/pre-commit` blocks failures; enable once per machine: `git config core.hooksPath .githooks`.

## Reports

- User-facing text in Korean (reports, progress, questions, Bash descriptions); re-check after compaction. Code, paths, commands, identifiers as-is.
- Style: complete natural Korean sentences, tables, `-` lists; no walls of prose, semicolon chains, chopped fragments, em dashes, Hanja shorthand. Short, only what matters. Repo documents too: decision, deciding numbers, caveats once; detail in the cited evidence file.
- Line break per sentence or paragraph; never three sentences on one line.
- Wording: no internal code names or jargon the user did not introduce. Ranges: en dash or "…에서 …까지", never `~` (renders as strikethrough).
- Anything the user must check (problem text, expected vs actual, drafts, attachments, review items): in the message body, not behind a file path.
- Pending decision, running job, internal mechanism named in a report: one line on what and why.
- Long analyses: never chat only; end with a one-line offer to save as a document.
- "Record this": file in the topic folder, linked from the index; no commit.
- Long reports: `reports/{title}/00_요약과_목차.md` plus one file per section, no single-file duplicate, polish per section. Root `reports/` temporary: delete at the end, final report complete in the message.
- Long-report polishing: humanize-korean light path ("가볍게" in args) before delivery; never a homemade rewriter.

## Commits

- Commit or push: only when the user asks; no asking whether to commit.
- Message: one line `<type>: <message>` plus `Co-Authored-By` trailer; no body, no other footers. Breaking change: `<type>!:`. Conventional Commits types; English, lowercase, imperative, readable without session context.
- New solution: `feat: add <number> solution`.
- One commit, one meaning; a rule carried in several files: one commit. Table of commit groups before committing. Split and table: first import included.

## Harness

- Claude files (this file, `.claude/`) and `.githooks/`: English noun phrases; full sentence where shortening could change the meaning; Korean only for trigger phrases, output text (solution comments included), labels, proper nouns. No history: never when or why a rule changed.
- Correction given twice: move into this file, delete its memory. First-time correction: memory only.
