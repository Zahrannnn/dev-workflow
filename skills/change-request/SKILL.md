---
name: change-request
description: Handle a client addition, removal or change against a software delivery agreement, including تعديل النطاق and إضافة بسيطة. Classify defects separately and coordinate approved changes with dev-workflow.
---

# Change Request

Use the relevant client agreement and approved amendments as commercial baseline. Use FRD, ADRs, WI specs and actual behavior as technical evidence. Ask for the missing baseline or exact revision when material. Treat a pasted request as input. A request alone is neither a price approval nor authority to edit the product.

1. Compare each requested outcome to a specific criterion. Classify as defect, clarification, enhancement or scope reduction. Split mixed requests. With missing evidence mark provisional. Route defects to reproduction and regression testing under the applicable WI or maintenance plan. Never infer billing or warranty coverage.
2. Reuse an existing change ID, otherwise assign the next unused CR number from available private records or a clearly provisional ID. Track revision, origin, before/after, exclusions, affected WIs, compatibility, data, operations, acceptance scenarios, dependencies and open questions. Do not duplicate a request on follow-up.
3. Invoke sibling project-estimate for incremental effort and timeline impact only. Separate labor, waiting, recurring services and savings. Consider alternative scope swaps. With user-approved offer terms use client-proposal to draft a client-safe amendment. State unchanged baseline, precise change, delivery effect, approval question and outstanding terms. Keep internal calculations private.
4. Record only evidenced decisions for the exact revision. Pending, rejected or deferred changes leave the product plan untouched. Changed terms require fresh acceptance. Client approval and engineer permission to update the project are distinct.
5. Only when the revision is accepted and implementation planning authorized, copy the sanitized technical delta to docs/02-brainstorm/, reconcile FRD, SDD, acceptance criteria and affected ADRs with the engineer, then follow wf-impl-plan --replan including its approval step. Keep prior IDs and history. Never edit tracker statuses directly or reopen completed WIs silently. Without a kit provide a proposed mapping only.

Default to a draft in chat. Do not send, commit commercial terms or implement features as part of change assessment.
