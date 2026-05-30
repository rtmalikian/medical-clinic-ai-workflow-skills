# Module Design Template

Use this template when adding a new medical office AI workflow skill.

## 1. Problem block
- What administrative pain does this solve?
- Who owns the workflow today?
- What is the measurable cost of the problem?

## 2. Current human workflow
List the exact atomic human steps.

## 3. Agentic replacement map
For each step, classify:
- automate
- draft
- summarize
- route
- verify
- escalate
- human-only

## 4. Inputs
List forms, calls, EHR resources, documents, payer portals, messages, and clinic policies.

## 5. Outputs
List task rows, message drafts, checklists, summaries, EHR drafts, reminders, and audit events.

## 6. EHR/FHIR touchpoints
List FHIR resources, scopes, read/write direction, and vendor caveats.

## 7. Safety boundaries
State what the AI must not do.

## 8. Demo test cases
Create at least three synthetic cases.

## 9. Acceptance criteria
Define how the clinic knows the pilot worked.
