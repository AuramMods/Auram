# Check the Adapt redesign

`adapt-coverage.tsv` maps the original save IDs to the approved design. The `spec` column is the line in `adapt-redesign-proposal.md` at `d6cd1420`. The audit reads that commit and checks each link against `adapt-skills.txt`. A blank result means unverified. Keep the historical inventory intact.

Run `python3 scripts/adapt_coverage.py --java /path/to/java --details` with Python 3.11+, a JDK 17 compiler or newer, and the pack's Forge server libraries. It prints the disposable directory, starts a fresh loopback server, captures the registered powers after Adapt starts and shuts down. `--jar /path/to/AuramExample-1.2.3.jar` replaces a jar in that copy only. Repeat it for coordinated builds. The fixture never belongs in the pack.

Use `--registry /path/to/adapt-registry.tsv` to inspect the same run with its neighboring `adapt-loaded.tsv`. The latter records the files Forge loaded and their SHA-256 hashes. `--review auram:nuclear/shield_fit` shows the player-facing text, enabled state, ranks and digest for that ID. Check the wording against actual behavior before entering the digest in `reviewed_text`.

Pass fresh JUnit XML directories with `--reports dir1 dir2`. Set `checks` to a JSON object mapping `unlock`, `purchase`, `off`, `I`, `II` and, where applicable, `III` to `fully.qualified.Class#test name` from the reports. A test can exercise several steps. Record the migration test in `migration`. For origins, pairs, playtests and shared checks, use `scenario` instead. Skipped, failed and missing tests give no credit. Use reports from the same build as the probe. Inspect the assertions and keep the gameplay evidence. The audit cannot judge whether a test proves what its name claims.

Record the owning source commit and the pack commit that installed the jar as full Git SHAs. `artifact` is `filename.jar@sha256` with the full hex digest. The audit compares the loaded mod with the checkout and that pack commit. Verify release provenance, remote merge and installation in Prism separately. Exit 1 means outstanding work. `--template` prints a blank ledger, not an update to the existing one.
