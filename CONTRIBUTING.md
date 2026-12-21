# How we work in git

## Rules

1. Nobody commits to `main` directly. Work on a branch, open a pull request.
2. One branch per task. Name it `<name>/<short-task>`, for example `irfan/rules-engine`.
3. Another member reviews and merges. Never merge your own pull request.
4. Commit small and often. Everyone must have commits, so each member owns at least one module.
5. Pull before you start: `git pull origin main`.

## Daily flow

```bash
git checkout main
git pull origin main
git checkout -b hasif/decision
# work, then
git add fuzzyad/decision.py tests/test_decision.py
git commit -m "Add decision step with levels and review flag"
git push -u origin hasif/decision
# open the pull request on GitHub
```

## Set your name once

Use the same email as your GitHub account, so your commits count as yours.

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Commit messages

Start with a verb, keep it under 70 characters: `Add`, `Fix`, `Update`, `Test`, `Docs`.
Good: `Add Streamlit results table`. Bad: `changes`.

## Pull request checklist

- [ ] The code runs and `pytest` passes
- [ ] You added or updated a test for your module
- [ ] The function signatures match `docs/INTERFACES.md`
- [ ] No data files, `.venv` or outputs are committed
- [ ] KDDTest+ is not used in any tuning step (NFR-4)

## Hard rules from the design

- KDDTest+ is used once, at the end. `data.load_train` refuses a file with "test" in its name.
- Tune only on the 80% training part. Check on the 20% validation part.
- The system only scores and flags. No code may act on traffic.
- Uploaded files are processed in memory and never saved.

## Conflicts

If git reports a conflict, do not delete the other person's lines. Ask them in the group chat, fix it together, then commit.
