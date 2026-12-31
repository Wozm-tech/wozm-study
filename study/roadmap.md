# WOZM — Initial Product Roadmap

This roadmap is a proposed sequence for discovery and validation. It is not a delivery commitment.

## Phase 0 — Validate the opportunity

**Goal:** Confirm the real user problems, data feasibility, and legal boundaries.

Work:
- Interview Muslim residents, students, workers, families, and visitors in several Chinese cities.
- Interview restaurant and hotel owners.
- Test existing specialist and mainstream discovery products.
- Review China-specific legal requirements with qualified counsel.
- Inspect the exact licenses of candidate open datasets.
- Measure open-data coverage and quality in selected cities.
- Choose the initial mapping approach after checking local requirements.

Exit criteria:
- A defined first user group and city scope.
- A documented legal-risk checklist.
- A data-source and license assessment.
- A prioritized MVP backed by user evidence.

## Phase 1 — Life Map and Business Portal MVP

**Goal:** Launch a useful, maintainable directory in a limited set of cities.

Core capabilities:
- Chinese-first responsive website with English support.
- Province and city navigation.
- Search by keyword and category.
- Map and list views.
- Place detail pages.
- Restaurant and mosque categories first, with room for hotels and shops.
- Free basic business registration and listing submission.
- Admin review, duplicate detection, and correction workflow.
- Owner-submitted versus reviewed status.
- Public phone, website, WeChat contact, and directions where supplied.
- Source and last-checked information.

Do not claim complete China coverage at this stage. Start with cities where records can be maintained.

## Phase 2 — Food Lens and Language

**Goal:** Help users understand Chinese menus, ingredients, and everyday phrases.

Capabilities:
- Chinese food vocabulary with Pinyin and English.
- Searchable ingredient glossary.
- Menu text translation and explanation.
- Packaged-food label assistance.
- Phrase cards for restaurant conversations.
- Explicit uncertainty and escalation when ingredients or preparation cannot be confirmed.

## Phase 3 — Stay and China Starter

**Goal:** Support longer stays and city life.

Capabilities:
- Hotel facilities and factual filters.
- City starter guides.
- Transport, connectivity, healthcare, and practical service information.
- Nearby places and services.
- Dated and sourced city content.

## Phase 4 — Community, Product Library, Heritage, and Calendar

**Goal:** Expand the platform after moderation and content processes are proven.

Capabilities:
- Public community resources and moderated discussions.
- Product information library.
- Cultural and historical educational resources, subject to legal review.
- Public events and calendar.

## Phase 5 — Open Data API

**Goal:** Let third-party developers use permitted WOZM data.

Capabilities:
- Versioned public API.
- Dataset catalog and downloadable snapshots.
- Attribution and license metadata.
- Rate limits and usage documentation.
- Correction and takedown process.
- Data freshness and quality reporting.

Publish only data that WOZM has the right to redistribute. Keep personal, private, restricted, and sensitive information out of public datasets.

## Metrics to evaluate

- Number of useful, current place records by city and category.
- Percentage of records with reliable coordinates.
- Percentage of records with source and last-checked metadata.
- Owner claim and update rate.
- Time to review a new listing or correction.
- Search success and map-to-contact conversion.
- User-reported accuracy and stale-record rate.
- Food Lens uncertainty and correction rate.
- API usage and downstream projects, once the API is public.

## First implementation decision

Do not begin by importing every available place in China. First select a small number of cities, audit the data quality, and prove that owners and users can keep records accurate. Expand only when the update and verification workflow works.
