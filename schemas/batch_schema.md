# Batch Processing Schema

## Input CSV

Required:

- `company_name`
- `website`

Optional:

- `country`
- `region`
- `priority_product`
- `notes`
- `known_contacts`
- `known_emails`

## Output Summary CSV

- `company_name`
- `website`
- `country`
- `fit_score`
- `fit_reason`
- `lead_product`
- `top_contact_name`
- `top_contact_title`
- `top_contact_linkedin`
- `best_email`
- `best_email_status`
- `general_email`
- `phone`
- `linkedin_company`
- `existing_robotic_mower_brand`
- `line_marking_signal`
- `source_count`
- `qa_status`
- `report_path`
- `next_action`

## Fit Score Guidance

- `A`: Clear professional groundcare/golf/sports turf channel, relevant brands,
  service network, and priority contact found.
- `B`: Relevant dealer/distributor but missing one key proof point such as
  decision maker, service network, or product category fit.
- `C`: Adjacent channel; useful only for niche scenario or later review.
- `D`: Not a practical target for current robotic mower / line-marking BD.
