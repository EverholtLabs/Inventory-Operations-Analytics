# Contributor guidance

## Changes and code review

- Commit directly to main only for low-risk work such as documentation, journals, typo fixes, small cosmetic edits and routine maintenance. Inspect the diff and run relevant checks first.
- Use a short-lived branch and a pull request for new features, behavior changes, significant fixes, security or permission changes, data migrations, major redesigns and release candidates. If a mistake could meaningfully affect users or the risk is unclear, use a pull request.
- Start from current main. Explain the change, risks and test results in the pull request. Keep sensitive data out of examples, logs and screenshots.
- Before merging, review the full diff in a separate pass for regressions, edge cases, privacy and unintended changes. Record findings and fixes. Label self-review honestly, including AI-assisted self-review. Never count it as independent approval.
- Retest fixes and check the final diff. Leave the pull request open if required tests, approvals or blocking fixes are pending. Preserve project-specific testing and release rules. Merging does not authorize publication or deployment.

## Documentation

- Update affected documentation as part of the change. Use README.md for purpose, current status and instructions. Keep tasks in issues and link to existing evidence instead of copying it. A clear commit is enough for routine edits unless a project rule requires more.
- For meaningful changes, record the date, what changed and why, a source reference, checks and remaining gaps in the relevant record. Identify proposals, experiments, fixes and releases accurately. Only claim a release or result with evidence. Preserve verified event dates when backfilling.
- Check changed links and examples. Exclude secrets, personal records, employer data and private discussions.
- Keep examples synthetic. For model changes, identify the input, units, formula or assumption and expected versus observed result. Update README.md when the example or interpretation changes. Distinguish illustrative outcomes from measured results.
