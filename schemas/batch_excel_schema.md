# Batch Partner Excel Schema

Use this reference when creating a full partner background workbook from a target company list.

## Required Columns

| Column | Meaning | Writing Rule |
|---|---|---|
| 编号 | Sequential number | Start from 1. Preserve input order unless ranking is requested. |
| 地区 | Country or region | Use the source region if present; normalize obvious values such as UK/England/Scotland/Northern Ireland/Ireland. |
| 公司名称 | Company name | Keep official English name. Do not translate company names. |
| 公司网址 | Official website | Prefer official website. Keep blank only if not found after reasonable search. |
| 公司类型 | Channel identity | Examples: 大型区域农机/园林机械经销商, 专业草坪/高尔夫设备经销商, 专业 groundcare 分销商/进口商, 运动草坪咨询/研究机构, 二手机械交易/设备销售平台. |
| 业务简介 | Concise company profile | 1 sentence in Chinese. Mention main brands, product categories, customer scenes, and service/channel capability when known. |
| 评级 | BD priority | Use A, A-, B+, B, B-, or C. Do not use unexplained custom labels. |
| 开发思路 | Actionable BD angle | 1-2 Chinese sentences. State priority, product angle, target scene, and next step. |

## Rating Rubric

`A`: Strong professional customer fit, meaningful regional coverage, service/support capability, and clear fit for robotic mowing or line-marking robot development.

`A-`: Strong target but one uncertainty remains: brand conflict, decision-maker access, region coverage, or whether they accept outside brands.

`B+`: Relevant candidate worth contacting, but scale, commercial customer base, or service capability needs validation.

`B`: Industry relevant but not a direct distributor/dealer target, such as manufacturer, consultant, media/community platform, or indirect channel node.

`B-`: Weak or narrow fit, usually local retail, second-hand trading, or unclear commercial customer reach.

`C`: Low current distribution value for the stated BD objective.

## Research Evidence Signals

Prefer official evidence for:

- branch network and regional coverage,
- brands carried,
- customer segments such as golf, sports turf, local authority, contractor, estate, landscaper, dealer network,
- service, parts, workshop, training, demo, installation, or after-sales capability,
- existing robotic mower, line marking, commercial mower, or professional turf automation relevance.

When evidence is incomplete, say so indirectly in the development approach:

- "需先确认其 commercial groundcare 客户占比"
- "规模和服务覆盖需进一步确认"
- "更适合作为行业资源/背书，而非直接经销商"

## Workbook Formatting

Required:

- sheet name: `潜在合作伙伴清单`
- optional support sheet: `评级说明`
- freeze panes at `A2`
- autofilter over all rows and columns
- Microsoft YaHei or another Chinese-capable font
- wrapped text for `业务简介` and `开发思路`
- readable widths: company/website/type/profile/development approach should not be cramped
- rating color coding:
  - A green
  - A- light green
  - B+ yellow
  - B orange
  - B- red/pink
  - C gray

## Final QA

Before final response, check:

- input company count versus workbook company count,
- headers exactly match the required 8 columns,
- no duplicate company names unless the source list contains duplicates intentionally,
- Chinese text reads normally,
- no blank `评级` or `开发思路` cells,
- output is `.xlsx`.
