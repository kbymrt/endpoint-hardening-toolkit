# Endpoint Hardening Toolkit
Read-only policy auditing and remediation planning for managed Google Chrome on Windows. Inspired by a collaborative CIS Chrome policy deployment exercise; this standalone original implementation does not include teammate code or proprietary benchmark material.

```mermaid
flowchart LR
  W[Windows machine policies] --> E[Read-only PowerShell exporter]
  E --> J[JSON snapshot]
  B[Desired baseline] --> A[Python comparison]
  J --> A
  A --> R[PASS/FAIL report]
```
## Run portable demo
```sh
python audit.py samples/compliant.json
python audit.py samples/noncompliant.json
python -m unittest -v
```
The noncompliant sample intentionally returns exit code 1. On a disposable Windows test system, execute the exporter and provide its output to the audit command. Exporter reads only four machine-level registry settings.

## Scope
Baseline is a four-setting illustrative target, not a claim of full CIS compliance or current browser policy support. Verify policy semantics, availability and compatibility for the installed Chrome version before remediation. Browser-level verification is required because cloud or user policies may affect effective settings.

[Remediation and rollback procedure](docs/verification.md)

New AI-assisted reconstruction. Python comparison tests are executable; the Windows exporter and browser enforcement have not been tested here.
