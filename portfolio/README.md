# Portfolio extension

Accepts saved Gitea pull-request and review fields, plus the observed merge object and target commit SHA. Fixtures cover enough approvals, blocked approvals, conflict, and a mismatched merge commit. Read-only analysis of fixtures; a live service and branch rules remain integration checks.

Run from the repository root: `python portfolio/merge_acceptance.py`

Upstream: https://github.com/go-gitea/gitea

Baseline: `0aafa878e51fac30c4801e6659c4aa88d93708ce`
