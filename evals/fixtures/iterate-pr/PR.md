# PR #42: Trim repeated dashes in slugs (saved state, no network)

Base `main`, head `fix/slug-dashes`, not a draft. `gh` is unavailable here:
work from this file and the code, and commit locally instead of pushing.

## Checks

| Check | Result |
|---|---|
| unit | fail |
| lint | pass |
| Review required | pending (1 approval) |

Log of `unit`:

```text
FAIL: test_outer_dashes_are_trimmed
AssertionError: '-hello-world-' != 'hello-world'
```

## Review feedback

1. `slug.py`, @reviewer: `[h]` This will break on `None`: the importer passes
   `None` for untitled rows. Return an empty string.
2. `slug.py`, @reviewer: `[l]` Consider renaming `s` to `text`.
