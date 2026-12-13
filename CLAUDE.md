# leetcode-solutions

LeetCode solutions read by beginners, so names and comments matter.
File locations and names follow README.md.

## Working rules

Claude and Codex both follow these. Keep the rule lines word for word.

- Reply language: All user-facing text in Korean (reports, progress, questions, Bash descriptions). Re-check after context compaction, where English drift recurs. Code, paths, commands, identifiers stay as-is.
- Report style: complete natural Korean sentences with tables and `-` lists; no walls of prose, no semicolon-chained or chopped fragments, no em dash, no Hanja shorthand (比). Only what matters, short. This holds for documents written into a repo (decision records, READMEs) too: state the decision, the numbers that decide it and the caveats once, and leave detail to the evidence file it cites.
- Comments: comment only what the code cannot show (reason, invariant, decision reference, risk). Never restate the code, repeat one sentence at several call sites, or state the same thing in two places. Before committing, list the added comment and docstring lines from the staged diff and delete those that fail this.
- Commit messages: One line `<type>: <message>` + `Co-Authored-By` trailer only. No body, no other footers; breaking change = `<type>!:`. Conventional Commits types; message in English, lowercase, imperative, readable without session context (no `R1`, `Phase 2`). One commit carries one meaning: split by unit (a rule change, a tool with its test, a skill, a vendored plugin), and a rule carried in several files changes in one commit. Show the groups as a table before committing; the split and the table apply to a first import too.
- Consistency: when a premise, link, or rule changes in one file, update every other file that carries it in the same task, then grep for leftovers.
- Cleanup: when a work unit ends, delete working copies, temp copies, and intermediate outputs without asking. First move any decision or evidence that exists nowhere else, then report what was moved and deleted. Open the target to judge; if it holds something substantial, say what it is before deleting, even when deletion was approved.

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

## Commits

- Commit or push only when the user asks; do not ask whether to commit.
- Types: feat, fix, perf, refactor, style, build, docs. A new solution is `feat: add <number> solution`.

## Coding principles

- Think Before Coding: Don't assume. Don't hide confusion. Surface tradeoffs.
- Simplicity First: Minimum code that solves the problem. Nothing speculative.
- Surgical Changes: Touch only what you must. Clean up only your own mess.
- Goal-Driven Execution: Define success criteria. Loop until verified.

## Harness

- Move a correction the user gives twice into this file; keep a first-time one in memory only, and delete the memory once moved.
- Do not record when or why a rule changed.
- When `AGENTS.md` changes, update the lines here that it points to, and the reverse.
