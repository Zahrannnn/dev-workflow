---
name: client-uat
description: Prepare or reconcile user acceptance testing with the client, sign-off sheets, اختبار قبول العميل or ملاحظات التجربة. Distinct from wf-wi-human-review and technical release readiness.
---

# Client UAT

## Prepare

Identify the approved scope revision and changes, target build or SHA, environment, roles, acceptance owner and test window. Use the FRD, docs/specs acceptance criteria, automation-test-cases, relevant WIs and actual demo availability. If the build or approved scope is missing, label the pack provisional. Attribute reported staging availability and distinguish it from independently verified deployment. Do not ask clients to test unverified production systems.

Translate criteria into client-language tasks with stable UAT IDs. Cover priority journeys, relevant denial paths, validation, duplicate actions, measurable outcomes, and role boundaries using synthetic fixtures and authorized test accounts. Include setup, reset and safe evidence instructions. Do not include credentials or personal data. Link requirements to scenarios in a private coverage table. Mark uncovered and unavailable features explicitly.

Provide the client table with ID, role, preconditions, steps, expected result, actual result, status, comment and evidence reference. Default to Not run and blank actual results. Add a separate sign-off block for build, environment, scope, open exceptions, decision, reviewer and date. Leave unsigned. Default to chat unless a local format is requested.

## Reconcile

Preserve original observations, tester, date, build and evidence per case. Record Pass, Fail, Blocked or Not run only from actual results. Automated checks and engineer approval do not count as client acceptance. Summarize totals, missing coverage and unresolved exceptions. A passed suite alone does not prove sign-off. Record explicit client acceptance only for the stated scope and revision. Flag ambiguous messages for confirmation.

Route confirmed deviations to a WI finding or maintenance WI with reproduction and regression criteria. Route extras through change-request. Identify affected retests and technical re-review after fixes. Do not carry acceptance to another build automatically. Do not alter WI status, publish, sign, deploy or close payment milestones.
