# Fictional control specifications

These specifications define the workflows used in the design walkthrough. The two Linux entries define the intended lab checks.

## AC-01

HR sends an offboarding event with the effective termination time. IT owns the task and must disable both the directory and finance application accounts within 24 hours.

## AC-02

The Finance Systems Owner reviews the full privileged-account export and signs by quarter-end. The owner assigns required removals to IT, which must complete them within five business days.

## CM-01

The standard release workflow blocks deployment until a passing QA record and Release Manager approval are attached to the change ticket. The deployment log records the ticket ID and time.

## CM-02

An emergency change may deploy before review. The designated Change Reviewer must record sign-off on the emergency ticket within two business days of deployment.

## BK-01

The finance database has a nightly 02:00 UTC backup. The console alerts Backup Operations on failure, and the team must record successful recovery within 24 hours of the scheduled start.

## BK-02

Backup Operations runs one finance database restore each quarter. The Finance Systems Owner compares the restored journal entries with the backup manifest, verifies that the ledger balances, and signs the validation record.

## PM-01

The Ubuntu lab baseline requires zero pending standard security updates at capture time. Collect the Ubuntu apt-check count with Lynis as supporting context. Record inconclusive if the count is unavailable or ambiguous.

## PM-02

The remediation standard assigns critical findings to Platform Operations and requires verified closure within seven calendar days. An approved exception must cover any delay. The register records detection, due date, owner, and rescan reference.

## LG-01

The Ubuntu lab baseline requires auditd to be loaded and active. Capture systemctl load and active states with Lynis as supporting context. Record inconclusive if the service state cannot be determined.

## LG-02

The monitoring service routes logging interruptions to the assigned responder, who must acknowledge each alert in the incident queue within one business day.
