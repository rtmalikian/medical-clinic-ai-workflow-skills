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

## open.epic MCP: Epic documentation lookup (added 2026-10-30)

Epic publishes a remote Model Context Protocol (MCP) server under the
open.epic programme. It is a **documentation/spec-lookup integration** for
developers building FHIR integrations — **documentation only, never patient
data**.

### What the server is — and is not

- **Is:** a way for an AI client (or a developer) to retrieve Epic's own
  integration documentation while planning or building a workflow's EHR
  integration: API specifications, interface summaries, additional
  documentation such as data-sharing playbooks and tutorials, and FAQs —
  including Epic on FHIR content.
- **Is not:** a patient-data or FHIR-resource server. It does not query
  `Patient`, `Observation`, `Encounter`, or any other FHIR resource; it is
  not a SMART on FHIR / OAuth endpoint and requires no credentials. Patient
  data in any real deployment flows **only** through a proper FHIR R4 client
  with SMART on FHIR authorisation — never through this MCP server.

Verified live on 2026-10-30: the server identifies itself as
**"open.epic MCP", version 4.0.9**.

### Server details

| Item | Value |
|---|---|
| URL | `https://mcp.open.epic.com` |
| Transport | Streamable HTTP |
| Protocol | MCP (JSON-RPC 2.0), `protocolVersion` `2025-03-26` accepted |
| Authentication | None documented |

### Live tools (discovered via MCP `tools/list`, 2026-10-30)

| Tool | Arguments | What it does |
|---|---|---|
| `search_documents` | `query` (string, ≤ 500 chars) | Keyword/phrase search across Epic documentation; returns documents with id, url, title, and snippet. |
| `get_document` | `document_id` (e.g. `api:x`, `tutorial:x`, `faq:x`, `interface:x:x`); optional `offset` (int) | Returns the full contents of one document; paginate with `offset` / `next_offset` in 20,000-character pages when a document is large. |

Typical flow: `search_documents` first, then `get_document` with a returned
document id for the full text.

### The no-PHI rule

Epic states that this server is **not designated to handle protected health
information (PHI) or confidential information**, and that the user is
responsible for anything they transmit to it. Use is subject to the open.epic
Terms of Use.

In substance: **never** send patient identifiers, MRNs, SSNs, dates of birth,
clinical notes, FHIR resource JSON for a real patient, or `Patient/<id>`
references in a query. Only send documentation-style queries — API names,
resource *type* names (e.g. `MedicationRequest`), and spec topics.

### AI-client setup

An example client config is checked in at the repo root:
`epic-mcp.mcp.json.example`

```json
{
  "mcpServers": {
    "open-epic-mcp": {
      "url": "https://mcp.open.epic.com",
      "transport": "streamable-http"
    }
  }
}
```

It is an example to copy, not a forced config. Which filename each client
reads: Claude Code reads `.mcp.json` (project root), VS Code reads
`.vscode/mcp.json`, and Cursor reads `.cursor/mcp.json` (project) or the
global MCP config in Cursor settings.

### Env-style usage notes

This repository is docs/config only for this integration — no skill or script
here calls the server today. If/when a client module is added, follow the
shared rollout convention:

```bash
EPIC_MCP_URL="https://mcp.open.epic.com"   # default; override only for testing
EPIC_MCP_ENABLED="true"                    # docs lookup is optional, never required
```

The workflow must work fully with the server disabled or unreachable
(graceful degradation, short timeout — 15s in the shared pattern), and any
future `tools/call` path must screen query text for PHI-like content and
refuse the call (logged, never silently sent).

### How these workflow skills would use it

Alongside — never instead of — the SMART on FHIR ladder above:

- When designing or updating a skill, look up the current Epic API
  specification for the FHIR resource types that skill touches (see
  "Common FHIR resources by workflow" above — e.g. `Claim` / `Coverage` /
  `DocumentReference` for prior auth, `DocumentReference` for referrals and
  records requests).
- Check interface summaries, playbooks, and FAQs before writing Epic-specific
  integration assumptions into a skill's EHR touchpoints.
- Record which spec was consulted when an implementation decision depends on
  Epic-specific behaviour, so it can be re-checked when the spec changes.

Source: Epic open.epic MCP documentation —
https://fhir.epic.com/documentation?docid=mcp

