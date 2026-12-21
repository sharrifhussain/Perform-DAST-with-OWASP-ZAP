# OWASP ZAP DAST Security Testing Project

## 1. Project Overview

This project demonstrates Dynamic Application Security Testing (DAST) using OWASP ZAP against a locally hosted Flask web application.

The objective was to identify common web application security weaknesses, apply security improvements, perform manual verification, and generate security assessment reports.

**Environment:** Authorized local lab only.

## 2. Tools and Technologies

- OWASP ZAP – DAST scanning
- Python – Application development and testing
- Flask – Web application framework
- SQLite – Database
- Flask-Limiter – Login rate limiting
- Ubuntu – Testing environment
- Docker – ZAP deployment
- cURL – Manual HTTP testing

## 3. Application Scope

The Flask application includes the following routes:

| Endpoint | Purpose |
|---|---|
| `/` | Home page |
| `/login` | User authentication |
| `/profile` | User profile display |
| `/search` | Database search |
| `/robots.txt` | Robots resource |
| `/sitemap.xml` | Sitemap resource |

ZAP Site Tree confirmed these six URLs.

## 4. Security Improvements

The following security controls were implemented or verified:

- Parameterized SQL queries to reduce SQL injection risk.
- Jinja template autoescaping to protect against reflected HTML injection and XSS.
- Password hash verification for login.
- Login rate limiting using Flask-Limiter.
- HTTP security headers:
  - X-Content-Type-Options
  - X-Frame-Options
  - Content-Security-Policy
  - Referrer-Policy
  - Permissions-Policy
- Session cookie configuration:
  - HttpOnly enabled
  - SameSite set to Lax
  - Secure disabled for the local HTTP lab environment.

**Production note:** HTTPS must be configured and SESSION_COOKIE_SECURE enabled before production deployment.

## 5. Manual Security Testing

| Test | Result |
|---|---|
| SQL injection payload test | HTTP 200; no SQL error disclosed |
| Reflected XSS payload test | Jinja autoescaping observed |
| Login rate limiting | HTTP 429 after the configured limit |
| Security headers | Five security headers observed |
| Session cookie | HttpOnly and SameSite=Lax verified |
| DOM XSS source inspection | No matching JavaScript DOM sinks found in inspected application files |

These tests provide evidence of the observed application behavior; they do not prove the complete absence of vulnerabilities.

## 6. OWASP ZAP Assessment

A fresh active scan was performed after clearing the previous in-memory ZAP alerts.

**Final isolated scan summary:**

| Severity | Alerts |
|---|---:|
| High | 0 |
| Medium | 0 |
| Low | 0 |
| Informational | 48 |
| **Total** | **48** |

All 48 alerts were categorized as `User Agent Fuzzer` informational alerts.

No High, Medium, or Low alerts were reported in this isolated scan.

### Important Assessment Notes

- Earlier scans reported potential XSS and SQL injection findings.
- Application changes were made and manual tests were performed.
- The fresh scan did not reproduce those earlier findings.
- The DOM-based XSS finding requires further browser-based investigation before it can be conclusively classified.
- ZAP Site Tree presence does not independently prove that every endpoint received full active testing.

## 7. Project Reports

Reports are stored in the `reports/` directory.

| File | Description |
|---|---|
| `zap-before-fixes.json` | Earlier scan results |
| `zap-final-alerts.json` | Previous alert export |
| `zap-after-fixes-alerts.json` | Earlier post-fix alert export |
| `zap-final-scan-alerts.json` | Previous scan export |
| `zap-isolated-final-alerts.json` | Fresh isolated scan results |
| `zap-final-report.html` | HTML scan report |
| `spider-results.json` | Spider results |
| `active-scan-status.json` | Previous scan status |
| `active-scan-alerts.json` | Previous alert export |

## 8. Limitations and Recommendations

- The assessment was performed in a local lab, not a production environment.
- The Flask development server and in-memory rate-limit storage are not production deployment configurations.
- Authenticated application coverage should be expanded where applicable.
- DOM-based XSS should receive additional browser-based testing.
- Remaining informational alerts should be reviewed for relevance.
- HTTPS, secure cookie settings, persistent rate-limit storage, and production-grade deployment should be configured before deployment.

## 9. Disclaimer

This project was conducted for educational and portfolio purposes against an application controlled by the tester.

Only authorized systems and applications should be scanned.

---

**Project:** OWASP ZAP DAST Security Testing  
**Environment:** Ubuntu VMware Lab  
**Application:** Python Flask  
**Assessment Tool:** OWASP ZAP
