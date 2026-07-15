# Search Playbook

Use this file when the target is a specific company plus one or more people, or when the user asks who inside a company is worth contacting.

## Query Matrix

Build queries from these blocks:

- Company: legal name, trading name, brand name, local subsidiary, website domain, old company name.
- Person: full name, initials, nickname, name + region, name + company, name + old employer.
- Role: director, managing director, owner, founder, sales manager, business development, product manager, category manager, dealer manager, country manager, regional manager, groundcare sales, turf, golf, operations, agronomy, service manager.
- Industry: groundcare, turf care, golf course maintenance, commercial mower, robotic mower, autonomous mowing, line marking, sports turf, landscaping, garden machinery, EPC, solar, BESS, renewable energy.
- Channel: dealer network, distributor, importer, appointed, partnership, agency, reseller, direct dealer, branch, service dealer.
- Source type: trade media, exhibition, association, webinar, podcast, award, press release, registry, LinkedIn.

## Language-Aware Search

Set a search language mode before contact-route research. Do not use English-only queries when the company is in a non-English market or the official site is not English.

- `fr`: France, French-speaking Belgium/Switzerland/Luxembourg/Quebec, `.fr` domains, French addresses, or French official pages.
- `en`: English-speaking markets or English official pages.
- `mixed`: multinational or unclear cases; run English plus the most likely local language.

For non-English targets, run local-language person/contact/legal queries before or alongside English queries. Record the language mode in the result notes, for example: `search_language_mode=fr; French official/contact/registry queries checked`.

### French Mode

For French/French-speaking companies, use French terms and French public-source habits:

- person contact: `"Nom Prenom" "Societe" courriel`, `"Nom Prenom" "Societe" email`, `"Nom Prenom" "Societe" téléphone`, `"Nom Prenom" "Societe" portable`, `"Nom Prenom" "Societe" mobile`, `"Nom Prenom" "Societe" contact`, `"Nom Prenom" "Societe" LinkedIn`.
- site search: `site:companydomain.fr "Nom Prenom"`, `site:companydomain.fr "courriel"`, `site:companydomain.fr "mailto:"`, `site:companydomain.fr "tel:"`, `site:companydomain.fr "@companydomain.fr"`.
- people/team pages: `nos équipes`, `notre équipe`, `équipe`, `équipe réseau`, `responsable magasin`, `responsable commercial`, `directeur commercial`, `service technique`, `SAV`, `atelier`.
- legal/leadership terms: `mentions légales`, `dirigeant`, `gérant`, `président`, `directeur général`, `fondateur`, `associé`, `SIRET`, `RCS`.
- registry/source checks: `site:pappers.fr "Societe"`, `site:societe.com "Societe"`, `site:annuaire-entreprises.data.gouv.fr "Societe"`, `site:bodacc.fr "Societe"`, `site:infogreffe.fr "Societe"`.

Keep English queries for LinkedIn and international trade sources, but do not mark the search complete until French official/contact/legal patterns have been tried.

## Broad Search Before Narrow Search

Start with ecosystem searches before `site:` searches:

- `"Brand" "Country" dealer network distributor`
- `"Brand" "Region" appointed distributor`
- `"Company" "dealer network" "trade media"`
- `"Company" "appointed" "business manager"`
- `"Person Name" "Company" "appointed"`
- `"Person Name" "Company" "LinkedIn"`

Example logic:

- Prefer `"Kress UK Ireland dealer network distributor"` over `"Kress dealers Ireland"` when looking for channel strategy.
- Trade media such as Turf Matters or Service Dealer may reveal a manager appointment, agency-to-direct-dealer shift, distributor restructuring, or strategic market-entry detail that official pages do not show.

After discovering strong domains, deepen with:

- `site:turfmatters.co.uk "Kress" "Ireland"`
- `site:servicedealer.co.uk "Kress" "dealer network"`
- `site:company.com "Person Name"`
- `site:linkedin.com/in "Person Name" "Company"`

## Contact-First Search

When a person or team list is found, switch immediately from company discovery to contact discovery. Do not continue writing company background until each relevant person has been checked for reachability.

Run contact-specific searches per person:

- `"Full Name" "Company" email`
- `"Full Name" "Company" mobile`
- `"Full Name" "Company" phone`
- `"Full Name" "Company" WhatsApp`
- `"Full Name" "@companydomain.com"`
- `"Full Name" "companydomain.com"`
- `site:companydomain.com "Full Name"`
- `site:companydomain.com "@companydomain.com"`
- `site:linkedin.com/in "Full Name" "Company"`
- `"Full Name" "Company" "contact"`

For French mode, also run:

- `"Full Name" "Company" courriel`
- `"Full Name" "Company" téléphone`
- `"Full Name" "Company" portable`
- `"Full Name" "Company" responsable`
- `"Full Name" "Company" dirigeant`
- `site:companydomain.fr "Full Name"`
- `site:companydomain.fr "mentions légales"`
- `site:companydomain.fr "nos équipes"`
- `site:companydomain.fr "mailto:"`
- `site:companydomain.fr "tel:"`

Then run domain-wide checks:

- `site:companydomain.com "tel:"`
- `site:companydomain.com "wa.me"`
- `site:companydomain.com "mailto:"`
- `site:companydomain.com "@companydomain.com"`
- `site:association-domain.com "Full Name" "Company"`

Prioritize public-confirmed reachability over seniority. A direct mobile or direct work email for a relevant manager is usually more useful than a senior title with no usable route.

## Person Verification Queries

Use these patterns:

- `"Full Name" "Company"`
- `"Full Name" "Company" LinkedIn`
- `site:linkedin.com/in "Full Name" "Company"`
- `"Full Name" "job title"`
- `"Full Name" "appointed" "Company"`
- `"Full Name" "joins" "Company"`
- `"Full Name" "former" "Company"`
- `"Full Name" "Company" "email"`
- `"Full Name" "Company" "phone"`

For same-name risk, add location, industry, brand, or previous employer.

## Source Use Rules

- Personal LinkedIn is best for current title and career sequence.
- Official company pages are best for current contact details and formal authority.
- Trade media is often best for strategic context: why someone was hired, what channel model changed, what brands are being pushed, and what market is being built.
- Exhibition and association pages are good for confirming public representation and industry relevance.
- Registries and filings are good for directors/owners, but may not show actual operational influence.
- Search snippets and aggregators are only leads unless the visible result clearly identifies an exact profile/title.

## Evidence Notes

For each important claim, capture:

- source title or domain,
- URL,
- publication/access date if visible,
- fact extracted,
- whether it supports identity, role, career history, decision power, contact route, or company strategy.

When facts conflict, prefer current higher-priority sources and preserve older facts as background.
