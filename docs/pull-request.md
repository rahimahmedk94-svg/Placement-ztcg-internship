# Pull Request: Week 1 Security Lab Foundation

## Changes
- .gitignore for secrets, keys, caches, and generated logs
- Gitleaks configuration (default and custom rules) with a pre-commit hook
- SECURITY.md and STRIDE threat model
- Deterministic synthetic SIEM log generator with 6 tests
- README with setup steps

## Validation
- [ ] Gitleaks directory scan passed
- [ ] Gitleaks history scan passed
- [ ] Pre-commit passed
- [ ] 6 pytest tests passed
- [ ] Generated events reviewed; no real data or secrets

## Branch Protection Recommendations for main
- Require a pull request before merging
- Require one approval where a reviewer is available
- Require status checks once CI is configured
- Block force pushes and branch deletion

## Note
The pre-commit hook uses a machine-specific path to gitleaks.exe.