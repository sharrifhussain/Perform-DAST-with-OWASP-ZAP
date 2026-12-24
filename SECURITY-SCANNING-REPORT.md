# Security Scanning Report

## Project
OWASP-ZAP-DAST-Project

## Scan Date
24 December 2026

## 1. GitLeaks - Secret Scanning

- Tool: GitLeaks
- Scan scope: Project repository and Git history
- Commits scanned: 5
- Secrets detected: 0
- Result: PASS
- Remediation: No exposed secrets detected.

Evidence: gitleaks-report.json

## 2. pip-audit - Dependency Scanning

- Tool: pip-audit 2.10.1
- Scan scope: requirements.txt
- Packages audited: 7
- Known vulnerabilities: 0
- Vulnerable packages requiring updates: 0
- Result: PASS

Evidence: pip-audit-report.json

## 3. Audited Dependencies

| Package | Version | Vulnerabilities |
|---|---|---|
| Flask | 3.1.3 | 0 |
| Werkzeug | 3.1.9 | 0 |
| Jinja2 | 3.1.6 | 0 |
| Click | 8.5.1 | 0 |
| Blinker | 1.9.0 | 0 |
| itsdangerous | 2.2.0 | 0 |
| MarkupSafe | 3.0.4 | 0 |

## 4. Dependency Remediation

No vulnerable dependencies were identified.
Therefore, no dependency upgrades were required.

## 5. Final Verification

- GitLeaks scan: PASS
- pip-audit scan: PASS
- Secret findings: 0
- Known dependency vulnerabilities: 0
- JSON reports generated: YES

## 6. Conclusion

Secret scanning and Python dependency auditing were
completed successfully.

No exposed secrets or known vulnerable dependencies
were identified in the scanned repository and
requirements.

The scan results have been documented for security
review and project submission.
