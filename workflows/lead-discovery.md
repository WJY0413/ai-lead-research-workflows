# Lead Discovery Workflow

Lead discovery starts from source lanes, not a sequence of unrelated company searches.

## Inputs

- region and language
- target channel role
- product or offer
- positive fit signals
- exclusions and conflicts
- desired depth: source plan, longlist, first wave, or deep review

## Sequence

1. Define an industry profile: buyer scenes, channel types, positive signals, disqualifiers, source lanes, scoring hooks, and target roles.
2. Build a source ledger covering official brand locators, associations, exhibitions, directories, partner pages, public procurement, local-language queries, and user files.
3. Capture raw rows before deduplication, including original names, URLs, categories, locations, and source IDs.
4. Normalize companies by legal/brand name, website domain, geography, and branch relationship while preserving aliases.
5. Classify each company as first-wave candidate, rating next, network seed, review later, verify later, or exclude with evidence.
6. Send only accepted companies into company background, key-person, or contact-route research.

## Evidence rule

A missing search result is not negative evidence. Use `verify_later` when the official website, company identity, or channel role cannot yet be confirmed.

## Output

Use the schemas in `../schemas/output-contracts.md`. Keep the first-wave queue materially smaller than the full company universe.
