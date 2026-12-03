# F-01: Late removal of finance application access

Control: AC-01
Status: Open
Owner: Finance application owner

## What happened

IT must disable both accounts within 24 hours of termination. For E1042, the directory account was disabled after 1 hour. The finance application account was disabled after 26 hours, missing the deadline by 2 hours.

Evidence: [AC-01 workpaper](AC-01-access-removal.md)

## Risk

A former employee could use access that remains active to view or change financial records.

## Corrective action

Determine why the finance application account was disabled late. Update the offboarding workflow to confirm both systems record a disable event and alert IT before the deadline if either event is missing.

## Retest

After the workflow changes, select a new termination. Compare its HR termination timestamp with both systems' disable timestamps. Verify that both accounts were disabled within 24 hours.