# IT general controls testing

An IT audit case study by Claire Torrez, a cybersecurity advisory consultant focused on GRC engineering, cloud compliance, and control testing. The workbook covers 10 controls across access, change management, backup, patching, and logging. It records eight manual operating tests with fictional evidence and two automated checks on one Ubuntu VM. The Design walkthrough tab records the assessment of all 10 fictional control specifications.

## Review the workpapers

- [Testing workbook](itgc-testing-workbook.xlsx)
- [Access removal workpaper](workpapers/AC-01-access-removal.md) based on fictional records
- [Production change workpaper](workpapers/CM-01-standard-changes.md) traces two deployments to their QA records and approvals.
- [Fictional manual test records](evidence/fictional/manual-test-records.md) support the other manual results.
- [Linux evidence and results](evidence/linux/) from one Ubuntu 24.04 lab VM. Includes the raw Ubuntu command outputs and an excerpt of the Lynis report with the relevant fields
- [Findings log](workpapers/findings.csv) and [exception request](workpapers/EX-01-audit-logging.md)

## Reproduce the Linux results

From the repository root, run `python3 evaluate_linux.py`. The script reads the saved Ubuntu output and writes `evidence/linux/results.csv`. The baseline run found 93 pending standard security updates and a missing, inactive auditd service unit.

## Applying the approach in production

Collect evidence across the asset inventory on a schedule. Use release and installation dates to test patch deadlines. Assign exception approval and finding closure to an independent reviewer.

## What I learned

The Ubuntu update count and the Lynis vulnerable-package count answer different questions. The test uses the Ubuntu count because the control measures pending standard security updates. A VM snapshot supports a conclusion for that host at collection time.
