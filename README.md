# Labmentix Week 3 – Public Website Security Check

## Purpose
A beginner-friendly, passive review of three public websites:
- SBI – sbi.co.in (banking)
- Amazon India – www.amazon.in (shopping)
- Dravidian University – dravidianuniversity.ac.in (college)

## Scope and safety
This repository is limited to publicly available checks. The helper makes a single normal HTTPS request per listed domain and records the response headers and certificate/TLS metadata. It does not scan ports, crawl pages, fuzz inputs, submit forms, brute-force accounts, or exploit vulnerabilities. Use SSL Labs and SecurityHeaders manually as required by the assignment.

## Free passive tools
1. SSL Labs: https://www.ssllabs.com/ssltest/
2. SecurityHeaders: https://securityheaders.com/

Enter one domain at a time. Save screenshots of the completed results in `evidence/`. Scans can take time and results can change, so record the date and exact hostname tested.

## Run the optional helper (Windows)
1. Install Python 3.10+.
2. Open Command Prompt in this folder.
3. Run: `python src/passive_check.py`
4. Review `evidence/passive_observations.json`.

The helper may fail if a site blocks automated requests or uses unusual network settings. That is not proof of a vulnerability.

## Evidence checklist
For each site:
- Run the SSL Labs Server Test and record the overall grade, supported TLS versions, and certificate observations.
- Run SecurityHeaders and record its grade and key missing/present headers.
- Save a screenshot of each completed result in `evidence/`.
- Update `evidence/scan_results_template.csv` with actual results.

## Report note
The accompanying report contains one verified search-indexed SSL Labs observation for Amazon India: grade B, assessed 15 December 2026, with TLS 1.0 and 1.1 support noted as the grade-cap reason. The SBI and Dravidian University live grades and all three SecurityHeaders grades were not independently verified during preparation; fill them from your own dated scanner screenshots. Do not present blanks or estimates as scan results.

## Key concepts
- HTTPS encrypts traffic between browser and website.
- A TLS/SSL certificate helps authenticate the site and enables encrypted HTTPS.
- Security headers instruct browsers to apply protections such as HSTS, CSP, clickjacking protection, and MIME-sniffing protection.

## Repository files
- `targets.csv` – allowed domains
- `src/passive_check.py` – passive header and certificate observer
- `evidence/scan_results_template.csv` – results worksheet
- `REPORT_NOTES.md` – report guidance
