# Threat Model (STRIDE)

## Overview
A local script that generates synthetic security events. It does not connect
to real accounts, APIs, or production systems.

## Assets
Source code, configuration, generated JSONL logs, repository history.

## Trust Boundaries
Developer machine -> local Git repository -> GitHub and its contributors.

## Threats and Mitigations
| Threat | Example | Mitigation |
|---|---|---|
| Spoofing | Commits under a false identity | GitHub 2FA, pull request review |
| Tampering | Unreviewed change to main | Branch protection, block force pushes |
| Repudiation | Author denies a change | Git history, pull request records |
| Information disclosure | Secret committed | .gitignore, Gitleaks pre-commit hook |
| Denial of service | Very large --count fills the disk | Use small counts; no upper limit is enforced yet |
| Elevation of privilege | Contributor gets excess rights | Least-privilege repository roles |