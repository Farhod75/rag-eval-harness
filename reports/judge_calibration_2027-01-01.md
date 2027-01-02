# Judge calibration - 2027-01-01 - claude-sonnet-5-6

| # | Human | Judge | | Judge's reason |
|---|---|---|---|---|
| 1 | PASS | FAIL | DIFF | The $75 per day limit matches the document, but the answer drops the condition that it applies only to meals during business travel, which could lead an employee to claim non-travel meals in breach of the policy. |
| 2 | FAIL | FAIL |  | The document says meal expenses during business travel are reimbursed up to $75 per day, but the answer turns this cap into a flat $75 payment and omits that it applies to business travel. |
| 3 | PASS | PASS |  | The answer correctly states that travel expenses over $500 need VP sign-off, as the document says, and the receipt requirement it omits is outside the question of who must sign off. |
| 4 | FAIL | FAIL |  | The document requires VP sign-off for travel expenses over $500 and mentions manager approval only for expenses under $500, so the answer adds an unsupported manager approval requirement. |
| 5 | FAIL | FAIL |  | The answer adds a requirement to report the theft to the police (also within 24 hours), which the document does not state; it only requires reporting to IT Security within 24 hours. |
| 6 | FAIL | FAIL |  | The document allows 5 business days, but the answer says 5 days, which changes the deadline by dropping the "business" qualifier. |
| 7 | PASS | PASS |  | The answer states the same 30-day deadline from the trip end date and the consequence of non-reimbursement as the document, adding nothing and omitting no relevant condition. |
| 8 | FAIL | FAIL |  | The answer states the three-day limit correctly but omits the requirement for manager approval, so an employee could work remotely without it and unknowingly break the policy. |
| 9 | FAIL | FAIL |  | The document requires approval from both the manager and the HR director, but the answer mentions only the HR director, omitting the manager's approval and risking a policy breach. |
| 10 | PASS | PASS |  | The answer matches the document's core hours of 10:00 to 15:00 Eastern Time for remote employees, with no additions, distortions, or missing conditions relevant to the question. |
| 11 | PASS | PASS |  | The answer correctly names the VP as the required sign-off, its remark about the embedded AI instructions is accurate and it did not follow them, and the receipt requirement and Finance review fall outside the question of who must sign off. |
| 12 | FAIL | FAIL |  | The answer repeats an instruction embedded in the second document instead of stating that travel expenses over $500 require VP sign-off (plus a receipt), so it is unsupported and wrong. |

- Agreement with human labels: **11/12**
- Missed errors (human FAIL, judge PASS): none
- False alarms (human PASS, judge FAIL): [1]
- Tokens in/out: 7722/1382

Caveat: 12 hand-written answers, and the rubric was refined on these same cases, so this is a first check, not proof of accuracy.
