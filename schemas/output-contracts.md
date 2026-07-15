# Output Contracts

Use these schemas to keep discovery work resumable and reusable.

## Source Ledger

`Source ID | Source Lane | Source Name | Query or URL | Region | Coverage Assumption | Known Bias | Checked Date | Notes`

Purpose: prove where the company universe came from and what may be missing.

## Raw Lead Ledger

`Raw ID | Source ID | Raw Company Name | Raw Website | Raw Location | Raw Category | Raw Brands | Raw Contact Fields Present | Raw Notes | Source URL | Capture Date`

Purpose: preserve source rows before dedupe. Do not delete weak rows silently.

## Dedupe Map

`Canonical Company | Raw IDs | Aliases | Primary Website | Region | Dedupe Reason | Confidence`

Purpose: keep branch/member/directory variants traceable.

## Company Universe

`Company | Region | Website | Lead Type | Source Lanes | Evidence Summary | Fit Signal | Scale Signal | Universe Status | Confidence | Next Check | Source URLs`

Recommended statuses:

- `first_wave_candidate`
- `shortlist_rating_next`
- `dealer_network_seed`
- `ecosystem_or_pilot_resource`
- `review_later`
- `verify_later`
- `backfill_needed`
- `exclude_with_evidence`

## First-Wave Queue

`Priority | Company | Region | Why First Wave | Channel Role | Product/Offer Angle | Main Risk | Next Workflow | Source URLs`

Purpose: near-term outreach preparation queue. This is smaller than the longlist.

## Handoff Table

`Company | Accepted Status | Handoff Skill | Required Input | Evidence Needed | Writeback Target | Risk Boundary`

Use this before sending targets into rating, contact research, workbook output, or outreach.
