## Pull request descriptions

Make your PR easy to review:

- Justify changes by including permalinks (commit/blob+lineno) to upstream evidence.
- Keep descriptions short and focused.
- Do not claim that you installed the package or ran tests; reviewers cannot verify it.
- Disclose AI assistance.

## Commit messages

- Never use `Co-authored-by` for AI tools.

## Patches in packages

- We strongly prefer that you submit patches as upstream issues/PRs first.
- We strongly prefer that you use the merged upstream commit in your patch directive, e.g. `patch("https://...", sha256=...)`.
- Add a 1-line code comment linking the `patch()` directive to the upstream issue/PR.

## Versions and dependency bounds

- Backward compat bounds are expressed as: `depends_on("foo@1:", when="@3:")`.
- Forward compat bounds are expressed as: `depends_on("foo@:4", when="@:5")`.
- Do not add forward compat bounds speculatively.
- Avoid mixing forward and backward bounds in a single `depends_on` statement (unless the package already uses this pattern).
- Upper bounds are inclusive (`@:2.1` means `<2.2`).
- Do not delete or rename existing versions; deprecate them instead.
