# CM-01: Standard production changes

## Scope and sample

Start with the [fictional deployment log](../evidence/fictional/cm-01/deployments.csv) for finance production in November 2026. Test both standard deployments. D-06 is an emergency change covered by CM-02.

## Test

Match each deployment to its [change ticket](../evidence/fictional/cm-01/change-tickets.csv). Verify that QA passed before deployment and that the Release Manager approved the change before deployment, as required by the [fictional workflow](../evidence/fictional/control-design.md#cm-01).

| Deployment | Ticket | QA evidence | Approval lead time | Result |
| --- | --- | --- | --- | --- |
| D-04 | CH-14 | QA-14 passed before deployment | 2 hours | Pass |
| D-05 | CH-15 | QA-15 passed before deployment | 4 hours | Pass |

Both standard deployments met the criteria. This result covers the two fictional standard deployments in scope.
