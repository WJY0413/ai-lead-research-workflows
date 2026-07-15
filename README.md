# AI Lead Discovery and Background Research Workflows

This repository packages a source-backed B2B research process for finding potential channel partners, deciding which companies deserve attention, mapping relevant people, and identifying public business contact routes. It is designed for an AI research assistant working under human review, not for unsupervised scraping or automatic outreach.

Its practical value is continuity: every candidate keeps a source trail, every exclusion needs evidence, uncertain facts stay unresolved instead of being guessed, and accepted companies move through a predictable handoff from discovery to contact preparation.

## Workflow

```text
source plan
  -> raw lead ledger
  -> normalized company universe
  -> first-wave shortlist
  -> company background
  -> key-person map
  -> public business contact routes
  -> reviewed outreach handoff
```

## Included

- lead-discovery and company-background playbooks
- schemas for source ledgers, longlists, first-wave queues, and batch output
- key-person and person-background search references
- public-business-contact research patterns
- workbook builder for curated partner rows
- background-report QA script
- conservative email-pattern candidate generator that labels outputs as inferred
- a daily Codex controller skill in the repository root
- fictional samples only

See [`SCRIPT_INDEX.md`](SCRIPT_INDEX.md) for the packaged script inventory.

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts\build_partner_workbook.py examples\sample_partner_rows.json examples\sample_partner_rows.xlsx
.\.venv\Scripts\python.exe scripts\qa_background_report.py examples\sample_background_report.md
```

To inspect possible address patterns without treating them as verified contacts:

```powershell
python scripts\generate_email_candidates.py --domain example.com --name "Alex Morgan" --known alex@example.com
```

Generated candidates are hypotheses. Do not send to them until a public source or an appropriate validation method confirms the route and the operator has a lawful basis to contact the person.

## Use with Codex

Clone or copy this whole repository into your Codex skills directory as `ai-lead-research-workflows`. The root `SKILL.md` makes the repository directly installable while keeping all scripts and references available. Ask it for a source plan, a first-wave lead queue, a company/person background report, or public contact-route research.

## Evidence and privacy boundary

- Prefer official/company-controlled sources for identity and current-role claims.
- Cite URLs and distinguish confirmed, inferred, stale, and unresolved facts.
- Do not publish real lead lists, named-person dossiers, private contact data, cookies, credentials, or research caches.
- Do not infer sensitive personal traits or use personal information unrelated to the business purpose.
- Respect website terms, robots/access controls, database rights, and applicable privacy/marketing law.

## Known limits

These workflows improve consistency; they do not guarantee that a company is a suitable partner or that a contact route is lawful or deliverable. Live facts such as roles and company status must be rechecked when used.

## License

MIT. See `LICENSE`.
