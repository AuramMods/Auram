---
name: pack-issue
description: File a GitHub issue for the Auram modpack when the user invokes $PackIssue or asks to make, open, or file an issue for something in this pack.
---

# PackIssue

File the issue in `AuramMods/Auram`, including when another repository owns the fix. “Fix X $PackIssue” requests an issue with an implementation plan. Carry out the fix or deployment only if the user also requests implementation.

## Build the issue from evidence

Use the pack's `ISSUES.md` filing format and search open and closed issues first. If the same problem is already tracked, add the new evidence there and return that URL. For a new issue, identify the observed and expected behavior, reproduction scenario, affected side, installed mod ID/version or pack file, and a concrete acceptance check. Identify hypotheses and missing evidence explicitly.

Inspect supplied logs, profiles and benchmarks. Cite the filename and the useful touchpoint, such as a timestamp, exception and stack frame, hot method, or metric with its units and workload. For performance issues follow the pack's perfkit guidance and distinguish user measurements from reproduced results. Keep large raw files out of the issue. Upload crucial user-supplied images through GitHub's issue attachment interface or an available GitHub attachment tool. Embed the resulting URLs with captions explaining what to look for, and verify the saved body contains them. If an upload fails, file the evidence you have, describe the missing image and report the attachment failure.

## Write the implementation handoff

Investigate these routes in order. In the issue's fix approach, link the chosen GitHub project and identify the relevant paths, config keys or source symbols. Explain what evidence supports the choice.

1. **Pack files.** If a config, shader, script, resource or file replacement solves the problem, name the file in `AuramMods/Auram`. Direct the implementer to make and test the change in a pack worktree, open a PR and automerge into `main`.
2. **Maintained mod or fork.** Match the installed mod to its source under `/Users/cyberpwn/development/workspace/AuramMods` and check its GitHub remote. Names of jars, projects and forks can differ. If ownership is unclear, check the AuramMods organization for the source. Name the actual `AuramMods/<repo>`, specify the source change, and instruct the implementer to commit and land it there, then run `$deploy-to-modpack` from that mod repository.
3. **Unmanaged mod.** Identify the upstream mod and installed version, link `AuramMods/AuramCore`, and describe the proposed compatibility mixin and its target as precisely as the evidence allows. Direct the implementer to land the mixin in AuramCore and run `$deploy-to-modpack` from AuramCore.

Include the landing steps in the issue itself. After each landing, fetch and verify the change on the remote default branch, then pull the corresponding local default checkout with `git pull --ff-only`, preserving local work. For either mod route this applies to both the source project and the pack. Require the deployed release jar's path and SHA-256 to match the jar on fetched `AuramMods/Auram` `main`; an open pack PR still needs to merge.

## File and verify

For every issue this skill creates, include `PLANNED` at creation, whether the user named the skill or asked in plain language. Choose one type (`bug`, `crash`, `performance`, or `enhancement`) and the applicable `client` and/or `server` labels per `ISSUES.md`. Omit side labels for pack tooling. Only the user adds `READY`.

Create the issue using the tracker tool or a multiline body file. For example, a client crash takes `gh issue create --repo AuramMods/Auram --title "$title" --body-file "$body_file" --label PLANNED,crash,client`. Read back the created issue, correct any missing labels or evidence links, and return its GitHub URL.
