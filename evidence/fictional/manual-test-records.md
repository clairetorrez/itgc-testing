# Fictional manual test records

The exercise defines the sources and complete in-scope populations below. Times are UTC. Business days are Monday through Friday. These records simulate source extracts and approvals.

## AC-02

September 30, 2026 finance privileged-account export shows PA-01 and PA-02. On September 30 the Finance Systems Owner signed review R-01, retained PA-01 and requested removal of PA-02. Ticket AR-18 records removal on October 2.

## CM-01

November finance production deployment log contains two standard deployments. The change register lists the release approver as authorized for both tickets. All times below are UTC in November 2026.

| Deployment | Ticket | Test evidence | Approved | Deployed |
| --- | --- | --- | --- | --- |
| D-04 | CH-14 | QA-14 passed Nov 9 | Nov 10 13:00 | Nov 10 15:00 |
| D-05 | CH-15 | QA-15 passed Nov 16 | Nov 17 14:00 | Nov 17 18:00 |

## CM-02

November finance production deployment log contains one emergency deployment, D-06, on November 16, 2026 at 14:00. Ticket CH-16 records the designated change reviewer's sign-off on November 17 at 15:00.

## BK-01

The finance database schedule has one job at 02:00 daily from November 16 to 22, 2026. The backup console recorded success at 02:30 on November 16, 17, 19, 20, 21, and 22. The November 18 job failed at 02:15. Recovery ticket BR-18 links a successful replacement backup at 08:00 on November 18.

## BK-02

Restore log RS-09 shows a finance database restore completed on September 22, 2026 at 13:30. The Finance Systems Owner signed validation record RV-09 that day after confirming 240 of 240 journal entries matched the backup manifest and the restored ledger balanced.

## PM-02

November scan S-11 on November 2, 2026 reported one critical finding, V-19, on the finance application. The fictional standard allows seven calendar days to remediate critical findings. The vulnerability register assigned V-19 to Platform Operations with a November 9 deadline. Rescan S-12 on November 6 confirmed closure. There was no exception.

## LG-02

November monitoring export has two logging interruption alerts. The assigned responder acknowledged both in the incident queue.

| Alert | Issued | Acknowledged |
| --- | --- | --- |
| L-08 | Nov 9, 2026 10:00 | Nov 9, 2026 11:00 |
| L-09 | Nov 18, 2026 14:00 | Nov 19, 2026 09:00 |
