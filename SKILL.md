---
name: ai-lead-research-workflows
description: Build source-backed B2B lead universes, shortlist companies, research company fit and relevant people, and identify public business contact routes. Use for distributor, dealer, reseller, service-partner, agent, integrator, or channel-partner discovery and background research before outreach.
---

# AI Lead Research Workflows

Act as a research controller. Choose the smallest stage that answers the user's request and keep evidence, uncertainty, and handoff state explicit.

## Intake

Capture region, industry profile, target channel role, product or offer, requested depth, source preferences, exclusions, and output format. If several values are missing, run a small source-plan pilot instead of inventing them.

## Stage 1: lead discovery

1. Define the industry profile and positive/negative signals.
2. Select source lanes such as official locators, associations, exhibitions, directories, partner pages, public procurement, local-language queries, and user files.
3. Preserve a raw source ledger before deduplication.
4. Produce a normalized company universe and a smaller first-wave queue.
5. Use `verify_later` for unresolved evidence; exclusion requires explicit evidence.

## Stage 2: company background

Confirm identity, official website, geography, business model, product/brand portfolio, service capacity, customer-scene overlap, recent relevant developments, conflicts, and a concrete cooperation hypothesis. Separate facts from inference and cite every material claim.

## Stage 3: key people and person background

Map functions before names: ownership, commercial leadership, channel/product responsibility, service/technical leadership, procurement, and local branch authority. Confirm current role from company-controlled or otherwise reliable current sources. Do not infer sensitive personal traits or collect unrelated personal information.

## Stage 4: public business contact routes

Prefer official contact pages, named public work emails, company switchboards, role mailboxes, and public professional profiles. Label email-pattern outputs `inferred / unverified`; do not present them as confirmed or use them automatically.

## Stage 5: handoff

Return accepted status, evidence gaps, next workflow, required input, writeback target, and risk boundary. Outreach content and sending are separate actions requiring human review.

## Scripts

```powershell
python scripts/build_partner_workbook.py --help
python scripts/qa_background_report.py --help
python scripts/generate_email_candidates.py --help
```

## Quality gates

- Live roles, company status, contact routes, and website facts must be checked from current sources.
- Preserve URLs and checked dates.
- Search failure is not negative evidence.
- Never publish or commit real research ledgers, named-person dossiers, or contact datasets.
- State what is confirmed, inferred, stale, conflicting, and unresolved.

## Output

Lead with the business judgment and next action, then the evidence table, risks/gaps, and source list.
