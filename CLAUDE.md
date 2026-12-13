# leetcode-solutions

초보자도 읽는 LeetCode 풀이 저장소라서 이름과 주석의 품질이 중요하다.
풀이 파일의 위치와 이름은 README의 구조 절을 따른다.

## 답변 언어

All user-facing text in Korean (reports, progress, questions, Bash descriptions). Re-check after context compaction, where English drift recurs. Code, paths, commands, identifiers stay as-is.

## 풀이 문체

1. 주석은 한국어로 쓴다. 메서드 첫 줄에 핵심 아이디어, 다음 줄에 `# 시간 복잡도: O(...)`를 적고, 인라인 주석은 비자명한 줄에만 단다. SQL 풀이는 첫 줄의 `--` 핵심 아이디어 주석만 둔다.
2. 주석 한 줄은 180자까지 쓸 수 있고, 그 안이면 여러 줄로 쪼개지 않는다.
3. 코드 스멜(오타, 내장 이름 가림, 죽은 분기)과 파이썬답지 않은 이름은 고치고, 더 빠른 최적해가 있으면 그것으로 바꾼다.

## 기록과 주석

핵심 아이디어 줄과 시간 복잡도 줄은 아래 Comments 규칙에서도 그대로 두고, em dash는 주석에도 쓰지 않는다.

- Report style: complete natural Korean sentences with tables and `-` lists; no walls of prose, no semicolon-chained or chopped fragments, no em dash, no Hanja shorthand (比). Only what matters, short. This holds for documents written into a repo (decision records, READMEs) too: state the decision, the numbers that decide it and the caveats once, and leave detail to the evidence file it cites.
- Comments: comment only what the code cannot show (reason, invariant, decision reference, risk). Never restate the code, repeat one sentence at several call sites, or state the same thing in two places. Before committing, list the added comment and docstring lines from the staged diff and delete those that fail this.

## LeetCode 관례

- 메서드 이름(camelCase), 매개변수 이름, 타입 힌트(`List[int]`)는 LeetCode 서명이므로 바꾸지 않고, 지역 변수와 내부 헬퍼만 snake_case로 쓴다.
- LeetCode가 미리 가져와 주는 이름(`List`, `Optional`, `ListNode`, `TreeNode`와 `collections`, `heapq`, `bisect`, `math`의 이름)은 import하지 않고 `pyproject.toml`의 ruff `builtins`에 등록한다.
- 따옴표는 건드리지 않는다. ruff format도 `quote-style = "preserve"`로 그대로 둔다.

## 검증

- 새 풀이는 사용자가 LeetCode에 직접 제출해 통과하면 별다른 조치 없이 다음 문제로 넘어가므로 따로 검증하지 않는다.
- 기존 풀이의 로직을 바꿀 때는 저장소 밖 임시 폴더의 브루트포스 비교로 결과가 같은지 확인한 뒤 커밋한다.
- 커밋 전에 `uv run ruff check .`와 `uv run ruff format .`를 돌린다.

## 커밋

커밋은 의미 단위(feat, fix, perf, refactor, style, build, docs)로 나누고, 새 풀이는 `feat: add <문제 번호> solution`으로 쓴다.
커밋과 푸시는 사용자가 명시적으로 요청할 때만 하고, 요청이 없으면 커밋할지 묻지도 않는다.
메시지 형식은 아래와 같다.

One line `<type>: <message>` + `Co-Authored-By` trailer only. No body, no other footers; breaking change = `<type>!:`. Conventional Commits types; message in English, lowercase, imperative, readable without session context (no `R1`, `Phase 2`). One commit carries one meaning: split by unit (a rule change, a tool with its test, a skill, a vendored plugin), and a rule carried in several files changes in one commit. Show the groups as a table before committing; the split and the table apply to a first import too.

## 코딩 원칙

아래 원칙이 풀이 규칙과 부딪히면 풀이 규칙을 따른다.
예를 들어 3번은 멀쩡한 코드를 고치지 말라고 하지만, 풀이를 다듬을 때는 코드 스멜과 이름을 고치고 더 빠른 최적해로 바꾼다.

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.
