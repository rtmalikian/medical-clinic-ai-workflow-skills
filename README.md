# Medical Clinic AI Workflow Skills: Atomic Automation Playbook for EHR-Integrated Healthcare Administration

**SEO description:** A modular, source-available library of medical office AI workflow skills for clinic automation, EHR integration, SMART on FHIR implementation planning, patient intake, prior authorization, referrals, appointment scheduling, chart preparation, patient messaging, lab follow-up, refill routing, billing support, and human-in-the-loop healthcare operations.

> Built for medical groups, independent clinics, healthcare operations consultants, and AI builders who need to map real front-desk/back-office human work into safe, auditable, EHR-aware agentic workflows.

## What this repository is

This repository is a **medical clinic AI automation skills library**. Each skill is a reusable module that breaks one clinic workflow into:

1. the current human process,
2. atomic human steps,
3. which steps can be assisted or replaced by an agentic tool,
4. required inputs and outputs,
5. EHR/FHIR integration touchpoints,
6. human-review checkpoints,
7. safety/compliance guardrails,
8. demo test cases, and
9. implementation acceptance criteria.

The goal is not to sell vague “AI agents.” The goal is to show a clinic owner, office manager, or medical director exactly where administrative work leaks time and how a safe AI-assisted workflow could reduce that burden.

## Who this is for

- Independent primary care practices
- Specialty clinics
- Behavioral health offices
- Urgent care groups
- Home care and caregiver-support organizations
- Clinical operations consultants
- Healthcare AI product builders
- EHR integration developers
- AI automation consultants selling to medical offices

## What this is not

This is **not** a diagnostic tool, clinical decision support product, emergency triage system, autonomous medical advice system, or production-ready HIPAA-compliant service.

All included examples are designed for **synthetic or de-identified data only**. Production use with PHI requires legal/compliance review, customer-specific security controls, BAAs where applicable, access controls, audit logging, and EHR vendor approval.

## Featured workflow skill blocks

| Skill | Clinic problem | Agentic opportunity | Primary EHR/FHIR touchpoints |
|---|---|---|---|
| [Patient Intake Triage](skills/patient-intake-triage/SKILL.md) | Messy calls/forms become incomplete visits | Structured intake, urgency/admin routing, missing-question prompts | Patient, Appointment, QuestionnaireResponse, Communication |
| [Appointment Scheduling](skills/appointment-scheduling/SKILL.md) | Slow booking, wrong visit types, avoidable phone tag | Slot matching, visit-type rules, confirmation drafts | Appointment, Schedule, Slot, Location, Practitioner |
| [Insurance Eligibility](skills/insurance-eligibility/SKILL.md) | Staff manually check benefits and miss issues | Eligibility checklist, payer-portal tasking, patient script drafts | Coverage, Patient, Account, ClaimResponse where available |
| [Referral Tracking](skills/referral-tracking/SKILL.md) | Referrals disappear between fax/portal/phone | Referral queue, missing-doc detection, follow-up cadence | ServiceRequest, DocumentReference, Task, Communication |
| [Prior Authorization](skills/prior-authorization/SKILL.md) | Prior auth consumes staff time and delays care | Requirements checklist, packet assembly, status follow-up drafts | MedicationRequest, ServiceRequest, Coverage, DocumentReference |
| [Pre-Visit Chart Prep](skills/pre-visit-chart-prep/SKILL.md) | Providers enter visits without concise context | Chart digest, open loops, missing labs/referrals, agenda draft | Patient, Encounter, Observation, Condition, MedicationRequest |
| [Patient Message Drafting](skills/patient-message-drafting/SKILL.md) | Portal messages pile up and mix admin/clinical work | Categorization, admin response drafts, clinical escalation | Communication, CommunicationRequest, Patient, Encounter |
| [Lab & Imaging Follow-Up](skills/lab-imaging-follow-up/SKILL.md) | Results and imaging tasks fall through cracks | Result queue, routing, normal-result template drafts | Observation, DiagnosticReport, Task, Communication |
| [Medication Refill Routing](skills/medication-refill-routing/SKILL.md) | Refill requests need protocol checks and routing | Protocol checklist, missing-visit/lab flags, staff draft | MedicationRequest, MedicationStatement, Observation, Encounter |
| [No-Show & Recall Follow-Up](skills/no-show-recall-follow-up/SKILL.md) | Missed appointments and care gaps reduce revenue/care continuity | Recall lists, reschedule drafts, outreach cadence | Appointment, CarePlan, MeasureReport, Communication |
| [Medical Records Requests](skills/medical-records-requests/SKILL.md) | ROI requests are manual and deadline-sensitive | Request classification, packet checklist, deadline tracker | DocumentReference, Binary, Patient, Provenance |
| [Billing Denial Support](skills/billing-denial-support/SKILL.md) | Denials sit unresolved or lack documentation | Denial summary, appeal draft, missing-doc checklist | Claim, ClaimResponse, ExplanationOfBenefit, DocumentReference |

## Suggested pilot packages

### 1. Front Desk Recovery Pilot
Best for clinics losing patients to missed calls and slow replies.

- Patient Intake Triage
- Appointment Scheduling
- Patient Message Drafting
- No-Show & Recall Follow-Up

### 2. Back Office Revenue Leakage Pilot
Best for clinics losing time and money on payer friction.

- Insurance Eligibility
- Prior Authorization
- Referral Tracking
- Billing Denial Support

### 3. Provider Time-Saving Pilot
Best for overburdened clinicians and MAs.

- Pre-Visit Chart Prep
- Lab & Imaging Follow-Up
- Medication Refill Routing
- Patient Message Drafting

## EHR integration strategy

This repository assumes an integration ladder:

1. **No EHR integration demo** — CSV/Google Sheet/synthetic JSON only.
2. **Read-only FHIR sandbox** — use SMART Health IT, HAPI FHIR, Medplum, or vendor sandboxes.
3. **SMART on FHIR launch** — launch inside an EHR with OAuth2/OIDC and least-privilege scopes.
4. **Read-only production pilot** — customer-approved EHR app registration and BAA/security controls.
5. **Human-approved writeback** — only after sandbox validation, audit logging, idempotency, and rollback planning.

See [docs/ehr-integration-playbook.md](docs/ehr-integration-playbook.md).

### open.epic MCP documentation lookup

The playbook also covers Epic's **open.epic MCP server**
(`https://mcp.open.epic.com`, Streamable HTTP) for looking up Epic API
specifications and integration guidance while planning a skill's EHR
integration. It is **documentation only — not patient data**: Epic states
the server is not designated for PHI, and patient data never flows through
it. See the "open.epic MCP" section in
[docs/ehr-integration-playbook.md](docs/ehr-integration-playbook.md) for
what the server is/isn't, its live tools (`search_documents`,
`get_document`), the no-PHI rule, and AI-client setup, and
[`epic-mcp.mcp.json.example`](epic-mcp.mcp.json.example) for an example MCP
client config.

## Recommended implementation stack

- **Frontend:** Next.js or lightweight React dashboard
- **Backend:** Fastify + TypeScript
- **Validation:** Zod for app DTOs, FHIR `$validate` for FHIR resources
- **FHIR:** SMART on FHIR client, fhir-kit-client, Medplum, or vendor sandbox
- **AI:** OpenAI-compatible provider through a server-side service only
- **Testing:** Vitest/MSW/Playwright or Python-based fixtures for non-UI demos
- **Ops:** audit log, rate limits, human approval queue, no-PHI demo mode

## Safety principles

- AI drafts; humans approve.
- Start read-only.
- Use synthetic data in public demos.
- Do not enter PHI without the right contracts and safeguards.
- Do not diagnose, treat, triage emergencies, or change clinical plans.
- Every outbound message and EHR writeback needs an audit trail.

## Repository structure

```text
skills/                         Atomic workflow modules
  <skill-name>/SKILL.md          Hermes-compatible skill documents
  <skill-name>/test-cases.md     Demo scenarios and fixtures
  <skill-name>/implementation.md Build checklist and acceptance criteria
docs/
  ehr-integration-playbook.md    SMART on FHIR and vendor integration notes
  safety-and-compliance.md       HIPAA-conscious implementation checklist
  module-design-template.md      Template for adding new workflow modules
templates/
  discovery-questionnaire.md     Clinic workflow discovery call questions
  pilot-proposal.md              Starter pilot proposal outline
  outreach-email.md              Cold outreach email for medical offices
scripts/
  validate_skills.py             Local skill/frontmatter validator
```

## Example outreach positioning

> I help medical offices reduce administrative burden with safe, human-reviewed AI workflow automation. Rather than starting with a chatbot, I map one workflow at a time — intake, referrals, prior auth, patient messages, chart prep, or follow-up — into atomic steps and build an assistive agent that drafts, organizes, checks, and escalates while staff stay in control.

## License

This repository is source-available under a **Commercial Evaluation License**. You may review it for evaluation and portfolio purposes. Commercial use, resale, client deployment, or derivative consulting materials require written permission from Raphael T. Malikian. See [LICENSE](LICENSE).

## Contact

Raphael T. Malikian, MBBS, BSc  
Email: rtmalikian@gmail.com  
LinkedIn: http://www.linkedin.com/in/raphael-t-malikian-mbbs-bsc-hons-71075436a  
GitHub: https://github.com/rtmalikian
