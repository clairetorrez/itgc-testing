# AC-01: Access removal

## Control

IT disables a departing employee’s directory and financial application accounts within 24 hours of the effective termination time.

## Risk

A former employee with active access could change financial records.

## Test design

1. Verify that HR starts the offboarding process.
2. Verify that IT owns account removal and that the procedure covers both systems and the 24-hour deadline.

## Test operating effectiveness

1. Reconcile the HR termination roster to an independent source for the test period.
2. Select a sample from the reconciled roster and document how you chose it.
3. Compare the effective termination time with the disable timestamp in each system.

## Decision rule

Pass if both accounts were disabled within 24 hours. Fail if reliable evidence shows either account missed the deadline. Mark the sample inconclusive if evidence is missing and you cannot establish a failure.

## Operating effectiveness result
 Test period: November 2026.

 Population and sample: The HR and payroll files both list E1042 with a November 12 separation date. I tested the sole termination in the fictional population.

 Deadline: November 13 at 17:00 UTC, 24 hours after the termination time in hr-terminations.csv.

 Directory: Disabled November 12 at 18:00 UTC, 1 hour after termination (directory-events.csv).

 Finance application: Disabled November 13 at 19:00 UTC, 26 hours after termination (finance-app-events.csv).

 Result: Fail. The finance application account was disabled 2 hours after the deadline.

 Finding: [F-01: Late removal of finance application access](F-01-late-access-removal.md)