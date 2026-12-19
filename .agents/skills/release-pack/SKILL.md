---
name: release-pack
description: Publish an Auram modpack update to launchers. Use for ReleasePack or requests to release the Auram pack. Commit and push release work, integrate it into main, and run the pack release script with player-facing notes.
---

# ReleasePack

Run from the Auram pack repository (`AuramMods/Auram`). Use
[`scripts/release.py`](../../../scripts/release.py) for the pack release. It
assigns the build number, publishes the Git tag and launcher delta, and verifies
and publishes the signed GitHub release assets. See the
[release setup](../../../distribution/LOCAL_BUILDS.md) for local tooling and
signing key configuration.

## Bring the pack to main

1. Fetch current `origin/main` and tags with `git fetch --tags origin`. Inspect
   staged, unstaged, and untracked files and compare local `main` and the
   relevant work branches with `origin/main`. Include all outstanding pack
   work intended for release, including additions and deletions. Use the
   active work and any branch the user identifies to determine scope. Keep
   credentials, local Prism state, runtime output, and benchmark or
   experimental branches out of the release. Preserve that work locally.
2. Commit pending pack changes with a descriptive message. Use
   `cyberpwn <danielmillst@gmail.com>` for commits and annotated tags. Push any
   release branches that need integration. Merge their pack changes into
   current `main`; if a branch mixes intended changes with local-only commits,
   carry only the intended commits or changes onto a branch based on
   `origin/main`. Use a clean worktree for integration if the active Prism
   instance has local edits. Follow `docs/MANUAL_CHANGE_PROTOCOL.md` if present,
   and use a PR if direct pushes to `main` are restricted.
3. Resolve merge conflicts and check the resulting pack tree, especially
   replaced mod jars and configuration edited on both branches. Push the
   integrated `main` to `origin` without force. Fetch and verify every intended
   change is on `origin/main`. Run the release from a clean checkout of the
   local branch named `main` at the integrated commit. The script pushes the
   branch checked out when it runs.

## Write notes and publish

If resuming an interrupted attempt for this update, finish the existing build
using the recovery commands below.

1. Use `python3 scripts/release.py --dry-run` to identify the previous reachable
   release tag and the net file delta. Review the Git history and final diff
   from that tag. Write concise Markdown for players covering concrete changes,
   fixes, meaningful mod upgrades, and any actions players or server operators
   need to take. Omit reverted work and internal changes with no user impact.
   Save the notes to a temporary file outside the pack and keep it until
   publication is confirmed.
2. Review changes since the last JEI export. For changed recipes, tags,
   ingredients, plugins or other catalog content, follow the export steps in
   `docs/WORLD_STARTUP.md` and land the new catalog first. If content is
   unchanged, reuse the parts. `--confirm-jei` confirms this review; never
   stamp stale data or guess the next build. Repeat the dry run after updates.
   Publish using the normal signed distribution. Let the release script run
   its own signing, upload, and verification steps.

   ```sh
   GIT_AUTHOR_NAME=cyberpwn GIT_AUTHOR_EMAIL=danielmillst@gmail.com \
   GIT_COMMITTER_NAME=cyberpwn GIT_COMMITTER_EMAIL=danielmillst@gmail.com \
     python3 scripts/release.py --confirm-jei --notes-file "$release_notes"
   ```

3. If an attempt created a release commit and tag but the push failed, fix
   the actual error and retry from that release's checkout with
   `--push-only --notes-file "$release_notes"`. If Git publication succeeded and
   the asset stage failed, use
   `--publish-bundles "$build" --notes-file "$release_notes"` to finish that
   tagged build. Existing drafts retain their notes. Avoid a second release
   commit for the same update.
4. Fetch and verify the remote release tag points to a commit on `origin/main`. Check
   that its `auram.json` names the build and the generated changelist, and
   confirm the GitHub release is public with the signed catalog and the
   changelog. Report the build, release commit and URL, and the main
   player-facing changes.
