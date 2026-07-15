# Search Patterns

Load this reference when running public business contact mining. Adapt terms to the company, country, and sector.

## Core Queries

```text
"Company Legal Name" "contact name"
"Company Legal Name" "@companydomain.com"
"Company Legal Name" "email"
"Company Legal Name" "telephone"
"Company Legal Name" "mobile"
"Company Legal Name" "supplier"
"Company Legal Name" "contract award"
"Company Legal Name" "procurement"
"Company Legal Name" "tender"
"Trading Name" "sales director"
"Trading Name" "business development"
"Person Name" "Company Name"
"Person Name" "@companydomain.com"
"Person Name" "mobile"
"Person Name" "LinkedIn"
site:companydomain.com "@companydomain.com"
site:companydomain.com "Person Name"
```

## Language-Aware Queries

Adapt the query language to the target market before fallback contact mining. Do not treat English as the default for non-English countries.

For every non-English target:

- identify the official site language, country, address, domain, and legal-source ecosystem;
- run local-language contact, role, and legal-page queries before or alongside English queries;
- record the language mode in notes, for example `search_language_mode=fr`.

## French / French-Speaking Public Sources

Use these for France and French-speaking targets:

```text
"Company Legal Name" "courriel"
"Company Legal Name" "email"
"Company Legal Name" "téléphone"
"Company Legal Name" "portable"
"Company Legal Name" "contact"
"Company Legal Name" "nous contacter"
"Company Legal Name" "mentions légales"
"Company Legal Name" "dirigeant"
"Company Legal Name" "gérant"
"Company Legal Name" "président"
"Company Legal Name" "directeur général"
"Company Legal Name" "responsable commercial"
"Company Legal Name" "responsable magasin"
"Company Legal Name" "SIRET"
"Company Legal Name" "RCS"
"Person Name" "Company Name" "courriel"
"Person Name" "Company Name" "téléphone"
"Person Name" "Company Name" "portable"
"Person Name" "Company Name" "responsable"
site:companydomain.fr "contact"
site:companydomain.fr "nous contacter"
site:companydomain.fr "mentions légales"
site:companydomain.fr "nos équipes"
site:companydomain.fr "notre équipe"
site:companydomain.fr "mailto:"
site:companydomain.fr "tel:"
site:companydomain.fr "@companydomain.fr"
site:pappers.fr "Company Legal Name"
site:societe.com "Company Legal Name"
site:annuaire-entreprises.data.gouv.fr "Company Legal Name"
site:bodacc.fr "Company Legal Name"
site:infogreffe.fr "Company Legal Name"
```

French source notes:

- `mentions légales` often reveals company email, publication director, SIRET/RCS, or legal operator.
- `nos équipes`, `équipe réseau`, `responsable magasin`, `service technique`, `SAV`, and `atelier` often reveal operational contacts.
- Pappers/Societe/Annuaire Entreprises can confirm legal names and dirigeants, but do not treat a registry director as reachable unless a public route is found.

## UK Public Sources

```text
site:find-and-update.company-information.service.gov.uk "Company Legal Name"
site:contracts-finder.service.gov.uk "Company Legal Name"
site:find-tender.service.gov.uk "Company Legal Name"
site:gwerthwchigymru.llyw.cymru "Company Legal Name"
site:publiccontractsscotland.gov.uk "Company Legal Name"
site:etendersni.gov.uk "Company Legal Name"
site:bidstats.uk "Company Legal Name"
site:gov.uk "Company Legal Name" "contract"
site:gov.uk "Company Legal Name" "telephone"
"Company Legal Name" "council" "contract award"
"Company Legal Name" filetype:pdf "email"
```

## Europe Public Sources

```text
site:ted.europa.eu "Company Legal Name"
site:ted.europa.eu "Trading Name"
"Company Legal Name" "award notice"
"Company Legal Name" "public procurement"
"Company Legal Name" "supplier contact"
"Company Legal Name" "VAT" "email"
```

## Trade And Channel Sources

Use these to identify sales/business roles and channel context:

```text
"Company Name" "dealer appointed"
"Company Name" "new partnership"
"Company Name" "sales director"
"Company Name" "business development director"
"Company Name" "hire manager"
"Company Name" "groundcare"
"Company Name" "sports turf"
"Company Name" "municipal"
"Company Name" "golf"
```

For UK groundcare and turf, useful source types include Service Dealer, Pitchcare, Turf Business, Golf Business News, Landscape & Amenity, dealer appointment news, manufacturer dealer pages, exhibition exhibitor lists, and association directories.

## Extraction Checklist

For each source, capture:

- Source URL and source type.
- Date or publication context.
- Legal/trading name match.
- Person name and role.
- Email, phone, mobile, WhatsApp clue, LinkedIn URL, contact form, or branch route.
- Why the route matters commercially.
- Confidence label: `Public confirmed`, `Public business route`, `Official routing`, `Likely work route`, `Inferred / unverified`, `Do not use`, or `Not found`.

## Email Pattern Logic

Use confirmed examples to infer, not invent.

```text
confirmed: james.sharrock@domain
confirmed: katrina.watson@domain
pattern: firstname.lastname@domain
candidate: adrian.dodd@domain -> Inferred / unverified
candidate: steve.hanlon@domain and steven.hanlon@domain -> Inferred / unverified, name variant unresolved
```

If only one confirmed email exists, the pattern is weak. If two or more same-domain examples use the same format, the pattern is stronger but still not public confirmation for other people.

## WhatsApp Handling

- Normalize mobile numbers into international format.
- If a number is from a public business source and WhatsApp can be reached, rank it above email for low-pressure BD first touch.
- Do not reveal product details in the first message when the user asks for a soft opening. Start by confirming the right person and asking permission to send a short note.
