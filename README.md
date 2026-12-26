# Placement ZTCG Internship: Week 1

Repository hardening, secret scanning, security governance, and synthetic
SIEM log generation.

## Setup
Requires Python 3, Git, and Gitleaks 8.30.1. Edit the Gitleaks path in
`.pre-commit-config.yaml` to match your machine.

```powershell
python -m pip install -r requirements.txt
python -m pre_commit install
```

## Usage
```powershell
python scripts/generate_logs.py --count 100 --seed 42
python -m pytest -v
```

## Secret Scanning
```powershell
$Gitleaks = "D:\gitleaks_8.30.1_windows_x64\gitleaks.exe"
& $Gitleaks dir . --config .gitleaks.toml --redact
& $Gitleaks git . --config .gitleaks.toml --redact
```

## Documentation
- [Security Policy](SECURITY.md)
- [Threat Model](docs/threat-model.md)
- [References](docs/references.md)
- [Pull Request Summary](docs/pull-request.md)

All generated data is synthetic.