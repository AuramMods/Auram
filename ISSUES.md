# Issues and labels

All Auram issues live in this repository's tracker, `AuramMods/Auram`. That
includes problems fixed in AuramCore, AuramAdapt or another AuramMods
repository. Agents file most issues, work on them and comment on them on the
user's behalf. This file says how to use the labels and what an agent does at
each step.

## Labels

| Label | Meaning | Added by |
|---|---|---|
| `bug` | Something works incorrectly | whoever files or triages |
| `crash` | The client or server crashes, or hangs until it is killed | whoever files or triages |
| `performance` | Correct but slow, wasteful or memory-hungry | whoever files or triages |
| `enhancement` | A new feature, request or improvement that is not a fix | whoever files or triages |
| `client` | Happens on the client: rendering, client tick, GUI, sound, input | whoever files or triages |
| `server` | Happens in server logic: the dedicated server, or the integrated server in singleplayer | whoever files or triages |
| `duplicate` | The same problem as an earlier issue | anyone, with a link to the original |
| `READY` | The user has reviewed the issue, agrees with it, and an agent can solve it end to end without human input | **the user only** |
| `STALL` | An agent took a READY issue and could not finish it | agents |
| `PLANNED` | The user requested filing via PackIssue, or a review agent judged the issue actionable, safe and worth doing | PackIssue or review agents |

### Type and side

Give every issue one type label: `bug`, `crash`, `performance` or
`enhancement`. A crash does not also need `bug`.

Add `client`, `server` or both for where the problem happens. A singleplayer
problem caused by server logic is `server`, because the integrated server
runs the same code as the dedicated server. Leave both off for issues about
the pack build, the launcher or release tooling.

### READY

READY is the user's approval. It means the user has read the issue, agrees
that its information and analysis are right, and expects an agent to be able
to take it from start to a deployed fix without asking anything.

- **Agents never add READY.** Not to issues they filed or refined, and not
  when they are sure the issue meets the bar. Say so in a comment instead,
  and the user decides.
- Agents may pick up READY issues on their own. They work on an issue without
  READY only when the user names that issue directly.
- Remove READY when adding STALL, and when reopening an issue.

### STALL

An agent that has taken a READY issue and cannot solve it stops work on it
instead of guessing:

1. It comments on the issue, explaining why it cannot solve it and what it
   would need ([format below](#stall-comment)).
2. It removes READY and adds STALL:

   ```sh
   gh issue edit <N> --repo AuramMods/Auram --remove-label READY --add-label STALL
   ```

The user answers, usually in a comment, and adds READY again. An issue with
both READY and STALL is ready, because READY was added after the stall. The
agent that picks it up removes STALL and reads every comment after the stall
comment before starting.

Stall when:

- the issue is too vague to know what "fixed" means;
- information is missing that only the user has: a reproduction, a world, a
  log, a capture, a decision;
- the proposed fix turns out to be wrong, and the alternatives need a decision;
- a real operation fails and cannot be worked around: a build, a test, a
  release, credentials;
- the fix would need changes far beyond what the issue describes.

Do not stall over something you can find out yourself by reading code, logs
or benchmarks, running the build, or reproducing the problem.

Do not merge or release a partial fix when stalling. Leave the work on a
branch or in an open PR and name it in the comment.

#### Stall comment

```markdown
**Stalled:** <one sentence on why this cannot be finished now>

**Tried:** what was investigated and attempted, and what happened.
**Blocked by:** the concrete error, the missing information or the open question.
**Needed to continue:** exactly what would unblock it, such as a question the
user can answer, a file or capture, or a choice between named options.
**Kept:** branches, commits, PRs and releases already made, so the next agent
resumes from them instead of repeating them.
```

### PLANNED

Every issue created at the user's request through [PackIssue](.agents/skills/pack-issue/SKILL.md) receives PLANNED at filing.

For a separate review, the reviewer adds PLANNED when the issue is:

- **real:** the cited code exists in the installed mod version and does what
  the issue says, and the cited benchmark numbers reproduce with perfkit;
- **actionable:** an agent could take it from claim to deployed fix without
  asking a question (the definition of ready in
  [performance/README.md](performance/README.md#definition-of-ready));
- **safe:** player-visible behavior and game state stay the same, threading
  and cache invalidation are sound, and nothing risks saves or desync;
- **worth doing:** the gain justifies the effort and risk;
- **verifiable:** its verification plan can actually be run;
- **independent:** it depends on no issue that is not PLANNED itself, and it
  does not conflict with another PLANNED issue on the same code.

The reviewer posts a `**Review: PLANNED.**` comment saying what was verified.
Issues that fail get a `**Review: not planned (<reason>).**` comment saying
what they would need. PLANNED does not replace READY, which stays the user's.
The user decides how automation uses PLANNED.

## Filing an issue

1. **Search first**, including closed issues:
   `gh issue list --repo AuramMods/Auram --state all --search "<keywords>"`.
   If the problem is already filed, add what you found to that issue as a
   comment instead of filing again.
2. **One problem per issue.** Related problems can link to each other.
   A set of call sites with one shared fix can be one parent issue with
   sub-issues.
3. **Title** the problem and where it happens, for example
   `Dynamic Surroundings scans nearby blocks every client tick`.
4. **Body:**

   ```markdown
   ## What happens
   The behavior, and what should happen instead.

   ## Where
   Mod, version and jar; client, server or both; steps or scenario to reproduce.

   ## Evidence
   Log excerpts, crash report, stack trace, screenshots, benchmark numbers.

   ## Suspected cause
   What the code shows, with file and method names. Say if it is unconfirmed.

   ## Fix approach
   The proposed change and the repository it belongs in.

   ## Acceptance
   How to tell it is fixed, including what must not change.
   ```

   Performance issues use the body in
   [performance/README.md](performance/README.md#issue-body) and take their
   numbers from perfkit, as [performance/AGENTS.md](performance/AGENTS.md)
   requires.
5. **Labels:** one type label, plus `client` and/or `server`. Add PLANNED when filing through PackIssue. Never READY or
   STALL.
6. **Context:** if you found the problem while working on something else, say
   what you were doing.

```sh
gh issue create --repo AuramMods/Auram --title "<title>" --label bug,client --body-file <file>
```

## Working on an issue

1. **Pick** an open READY issue, or the issue the user named. Skip issues
   whose `Depends on` section lists an open issue, and issues with an active
   claim.
2. **Claim** it with a comment: `Claimed by <agent or run ID> at <UTC time>`.
   Then re-read the comments. If another agent has an earlier claim that is
   still active, delete your comment and pick another issue. All agents use
   the same GitHub account, so the comment, not the assignee, identifies the
   claim. A claim with no comment, commit or PR activity for 12 hours is
   stale. Another agent may take it over and say so in its own claim comment.
3. **Record what matters** for whoever comes next as comments: the confirmed
   root cause, decisions made, approaches ruled out. Not routine progress.
4. **Fix** it in the repository the fix belongs in (see the table in
   [performance/README.md](performance/README.md#fix), which applies to every
   issue type). A PR in another repository references the issue as
   `Refs AuramMods/Auram#N`, never `Fixes`. A closing keyword would close the
   issue when the PR merges, before the fix reaches the pack.
5. **Close** it once the fix has shipped in a pack release, or once it is
   merged for changes that do not ship in the pack. The closing comment says
   what was wrong, what changed, the commits or PRs, the mod release and pack
   build, and how the fix was verified.
6. **Cannot finish?** [Stall](#stall) it.

## Other changes agents may make

- **Comment** findings on any issue.
- **Fix labels:** correct a wrong type or side label.
- **Refine:** fill in or correct the structured sections of an issue body,
  such as evidence, suspected cause and fix approach. Keep the user's own text,
  and comment on what changed. When an issue looks complete enough for READY,
  comment `Ready for review:` with a short summary, and leave READY to the user.
- **Mark duplicates:** add `duplicate`, comment with a link to the original,
  and close it:
  `gh issue close <N> --repo AuramMods/Auram --reason "not planned" --comment "Duplicate of #<M>"`.
- **Reopen** a closed issue whose fix did not work, or whose gain did not show
  up in a later benchmark. Comment with the evidence, and make sure READY is
  removed.

Agents do not add READY, close issues that are neither fixed nor duplicates,
delete issues, or delete comments other than their own claim comments.

## Quick reference

```sh
gh issue list --repo AuramMods/Auram --label READY --state open      # the work queue
gh issue list --repo AuramMods/Auram --label STALL --state open      # waiting on the user
gh issue view <N> --repo AuramMods/Auram --comments
gh issue comment <N> --repo AuramMods/Auram --body-file <file>
gh issue edit <N> --repo AuramMods/Auram --add-label performance,server
gh issue edit <N> --repo AuramMods/Auram --remove-label READY --add-label STALL
gh issue close <N> --repo AuramMods/Auram --comment "<what shipped and where>"
```
