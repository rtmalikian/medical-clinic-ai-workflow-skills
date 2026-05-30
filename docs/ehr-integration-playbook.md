# EHR Integration Playbook: SMART on FHIR First, Writeback Last

## Recommended integration ladder

### Stage 0: Synthetic demo

Use CSV, JSON fixtures, or a local FHIR bundle. No real PHI.

### Stage 1: Read-only FHIR sandbox

Use public/sandbox FHIR servers such as:

- SMART Health IT Launcher: https://launch.smarthealthit.org/
- HAPI FHIR public server: https://hapi.fhir.org/
- Medplum development project: https://www.medplum.com/
- Epic on FHIR sandbox: https://fhir.epic.com/
- Oracle Health/Cerner sandbox documentation: https://docs.oracle.com/en/industries/health/millennium-platform-apis/

### Stage 2: SMART on FHIR launch

Implement OAuth2/OIDC with SMART App Launch:

- authorization code + PKCE;
- `openid fhirUser` where identity is needed;
- least-privilege scopes;
- `launch` context for EHR launch;
- standalone launch for demos;
- discovery via `/.well-known/smart-configuration`.

Primary standard: https://hl7.org/fhir/smart-app-launch/

### Stage 3: Read-only production pilot

Only after:

- customer approval;
- EHR app registration;
- BAA/security review;
- role-based access mapping;
- audit logging;
- rate limits and error handling.

### Stage 4: Human-approved writeback

Writeback is optional and should default off. Before enabling:

- validate in sandbox;
- use idempotency keys;
- show source and proposed write to a human reviewer;
- record audit event;
- prefer Task/Communication drafts before modifying clinical records;
- avoid overwriting clinician-authored content.

## Common FHIR resources by workflow

| Workflow | Likely resources |
|---|---|
| Intake | Patient, Appointment, Questionnaire, QuestionnaireResponse, Communication |
| Scheduling | Appointment, Schedule, Slot, Location, Practitioner |
| Eligibility | Coverage, Patient, Account, ClaimResponse where available |
| Referral | ServiceRequest, Task, DocumentReference, Communication |
| Prior auth | ServiceRequest, MedicationRequest, Coverage, DocumentReference, Task |
| Chart prep | Patient, Encounter, Condition, Observation, MedicationRequest, AllergyIntolerance, DiagnosticReport |
| Messaging | Communication, CommunicationRequest, Task |
| Labs/imaging | Observation, DiagnosticReport, ServiceRequest, Task |
| Refills | MedicationRequest, MedicationStatement, Encounter, Observation |
| Records requests | DocumentReference, Binary, Consent, Provenance |
| Denials | Claim, ClaimResponse, ExplanationOfBenefit, DocumentReference |

## Vendor notes

- **Epic:** use open.epic / Epic on FHIR sandbox and app registration.
- **Oracle Health / Cerner:** use Oracle Health Millennium Platform APIs.
- **athenahealth:** use athenahealth developer portal and FHIR/API docs.
- **eClinicalWorks:** use eClinicalWorks Open Development portal.
- **NextGen:** use NextGen API Developer Portal; expect login-gated details.

## First technical implementation

For a portfolio demo:

1. Define synthetic fixture bundles per skill.
2. Build a read-only FHIR client interface.
3. Normalize EHR data into a workflow-specific `CaseFile` object.
4. Generate agent draft/checklist outputs.
5. Store outputs in a human approval queue.
6. Mock writeback as an audit event.
7. Add SMART/FHIR config placeholders in `.env.example`.
