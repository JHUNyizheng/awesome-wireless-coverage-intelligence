# Reviewed release workflow

Repository: [the existing public index](https://github.com/JHUNyizheng/awesome-wireless-coverage-intelligence). Keep its URL. Use a dedicated branch and a pull request. Do not push to the default branch from a release script.

## Local checks

Use Python 3.11+ with the two packages listed in [requirements.txt](requirements.txt). PowerShell 7 wrappers and the checks below run from the repository root.

~~~sh
python -m pip install -r requirements.txt
python scripts/render_index.py --check
python scripts/compare_reported.py
python scripts/validate_rme.py
python scripts/release.py check-manifest
python scripts/link_audit.py
python scripts/release.py build
python scripts/release.py check
~~~

For PowerShell use `./scripts/check_resources.ps1`, `./scripts/check_public_links.ps1`, then `./scripts/build_release_bundle.ps1 -SkipPublicLinkCheck`. The last flag avoids duplicating a completed check; the build still verifies complete passing URL evidence. Changes to index data require a regenerated view and a fresh live check. On a transient failure, the retry option reuses only successful responses from the current UTC day.

The first manifest check verifies a fresh checkout. After intentional edits, use `python scripts/release.py manifest` to refresh the tracked inventory and include it in the review. The build refreshes both manifest files after rechecking links. The ZIP must match the resulting tree, including the two fresh manifests. A later CI run can have a different digest because it records new network timestamps.

The frozen source inspection and current maintenance check answer different questions. Neither substitutes for a dated human review. Check any undecided rights before expanding the scope. Never add observations, weights, manuscripts, locally stored source papers, secrets or private author information.

## Remote gates

Review the diff and open a PR on the existing project. Require the resource-check job (structure, live links, release build and independent archive checks). After it passes, merge through the PR and verify the default branch run. Create tag `v0.4.0` at the verified merge and attach the validated ZIP and digest from that run. Record the PR, commit, tag and release URL. A local archive is a candidate, not a public release or a journal submission.
