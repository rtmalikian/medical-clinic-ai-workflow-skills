# Safety and Compliance Checklist for Medical Office AI Workflow Automation

> This is implementation guidance, not legal advice. Production healthcare deployments require qualified legal, security, compliance, and clinical review.

## Scope boundaries

- Administrative support only.
- No diagnosis, treatment recommendations, emergency triage, or autonomous clinical decision-making.
- AI outputs are drafts until approved by authorized staff.
- Demo environments must use synthetic or properly de-identified data only.

## No-PHI demo rule

Public demos must display a clear warning:

> Demo environment — do not enter real patient information or PHI.

Disable or mock:

- real EHR connections;
- file uploads containing patient records;
- live SMS/email/portal sends;
- analytics/session replay that could capture PHI;
- production webhook receivers.

## BAA and vendor controls

Before PHI use, confirm:

- customer BAA;
- hosting/provider BAA where applicable;
- model/LLM provider terms and BAA where applicable;
- logging/observability vendor controls;
- SMS/email/transcription/OCR subprocessor terms;
- retention/deletion/breach notification procedures.

## Human approval gates

Require human approval before:

- sending patient messages;
- creating/modifying/canceling appointments;
- writing to the EHR;
- changing demographics/insurance;
- closing clinical tasks;
- submitting prior authorization or payer documentation;
- sending bulk outreach.

## Audit log fields

Minimum useful audit event:

- event id;
- organization id;
- user id;
- patient id or redacted patient reference;
- workflow module;
- source data references;
- AI model/prompt version;
- draft output hash or redacted summary;
- human reviewer;
- approval/rejection/edit action;
- timestamp;
- downstream system action id.

## LLM safeguards

- Minimize prompt data.
- Strip unnecessary identifiers where possible.
- Validate structured outputs against schemas.
- Do not log raw prompts containing PHI.
- Use deterministic templates for high-risk messages.
- Detect urgent/clinical content and escalate to staff.
- Version prompts and keep regression test cases.
