# WOZM Open Data Strategy

## 1. Objective

Make WOZM useful as both a consumer platform and a reusable source of structured, responsibly published information about places and services relevant to Muslim life in China.

The open-data layer should let other developers build maps, city guides, research tools, and community applications without having to collect every record from scratch.

## 2. Separate the code, the data, and the hosted service

These are different assets and may need different licenses and policies:

- **Source code:** The software used to run WOZM.
- **Open datasets:** Records that WOZM has the right to redistribute.
- **Hosted services:** WOZM-operated search, maps, moderation, and business tools.
- **Restricted data:** Personal information, private submissions, documents, and third-party data that cannot be redistributed.

An open-source code license does not automatically make every dataset open.

## 3. Potential data sources

### Foursquare FSQ Open Source Places

FSQ Open Source Places was discussed during initial discovery as a potentially useful source of global points of interest. It may provide a starting layer for place names, categories, and coordinates.

Before using any release:
- Inspect the exact release and its LICENSE and NOTICE files.
- Confirm whether the license applies to the dataset files and derived or redistributed datasets.
- Preserve required attribution and notices.
- Measure China coverage by province and city.
- Test category accuracy, duplicate rates, coordinate quality, and freshness.
- Do not treat a place category or name as proof of halal status.
- Keep source identifiers and provenance for every imported record.

The open dataset and Foursquare's commercial API are separate products. Do not assume that API pricing or API terms apply to the downloadable dataset, or vice versa.

### OpenStreetMap

OpenStreetMap may provide geographic context such as roads, boundaries, and mapped places. Its ODbL terms include attribution and share-alike obligations for qualifying derivative databases. Review the license and database obligations before combining or redistributing data.

### Local mapping providers

A China-focused mapping provider such as Amap may be useful for map rendering, geocoding, place search, and navigation. Review API access, permitted uses, display requirements, quotas, coordinate systems, and China-specific rules before selecting it.

### Direct business submissions

Business owners may submit their own names, locations, menus, contact details, and facilities. Store the submitter, submission date, consent, review status, and update history.

### Community corrections

Users may suggest corrections or report closed, moved, or inaccurate places. Community reports should be treated as signals for review, not automatically accepted as verified facts.

## 4. Data model principles

Every place record should support:

- Stable WOZM ID.
- Original source ID and source name.
- Chinese name and optional translated names.
- Category and subcategory.
- Province, city, district, and address.
- Latitude and longitude, with coordinate reference information.
- Phone, public website, and public WeChat contact if supplied.
- Opening hours and last-updated date, when available.
- Facilities and food attributes as separate fields.
- Evidence references for important claims.
- Submission, review, and verification status.
- Created, updated, and last-checked timestamps.
- Source license and redistribution eligibility.

Do not collapse all information into a single “halal” boolean. Store individual facts and evidence separately.

## 5. Suggested verification states

- **Imported:** Imported from an external dataset; not independently checked by WOZM.
- **Owner submitted:** Supplied by the business owner; not independently checked.
- **Community reported:** Suggested or corrected by a community member.
- **Reviewed:** Checked by a WOZM reviewer against a defined checklist.
- **Document verified:** Supporting documentation was reviewed; show its scope, issuer, and validity where appropriate.
- **Needs update:** Information may be outdated or disputed.

A verification label must explain what was checked, by whom or by what process, and when. A generic “verified” badge should not imply religious certification unless that is exactly what has been established.

## 6. API concept

Possible public endpoints:

- `GET /api/v1/places` — search places using city, category, and other permitted filters.
- `GET /api/v1/places/{id}` — retrieve one public place record.
- `GET /api/v1/regions/provinces` — list supported provinces.
- `GET /api/v1/regions/cities?province={id}` — list cities in a province.
- `GET /api/v1/categories` — list categories.
- `GET /api/v1/datasets` — list available datasets, licenses, and update dates.

The final API should document rate limits, attribution, data freshness, fields, language behavior, and license restrictions.

## 7. Licensing approach

Choose licenses separately for software and data.

- **Software:** AGPL-3.0 can encourage hosted modifications to remain available to users; Apache-2.0 is more permissive for reuse. Decide based on the desired contribution and adoption model.
- **WOZM-created factual datasets:** Evaluate a suitable data license such as ODbL or CC BY 4.0, after legal review and a clear understanding of database rights.
- **Third-party records:** Retain the original source license and do not relicense records unless the source terms permit it.
- **Business submissions:** Obtain clear permission for public display and define whether the data may be redistributed through the open API.

Do not combine data with incompatible licenses into one downloadable dataset without resolving the legal implications.

## 8. Data quality and update process

1. Import a permitted source snapshot.
2. Normalize names, categories, addresses, and coordinates.
3. Deduplicate using source IDs and cautious matching.
4. Record provenance and license metadata.
5. Identify records in China and measure coverage.
6. Invite owners to claim and update listings.
7. Review community corrections.
8. Publish only fields that are permitted and appropriate.
9. Track stale records and provide a correction process.
10. Publish dataset version, update date, and known limitations.

## 9. Privacy and safety

Never include private phone numbers, personal accounts, private group membership, private messages, identity documents, or sensitive user profiles in open datasets. Public business contact details should only be published with an appropriate basis and permission. Protect admin credentials and submitted documents.

## 10. Initial validation tasks

- Download a permitted FSQ Open Source Places release and inspect its license files.
- Measure China records by province, city, and category.
- Sample records in several cities and manually assess accuracy.
- Compare coverage with local mapping and open geographic sources.
- Test duplicate detection and coordinate consistency.
- Estimate storage, import, and update costs.
- Review all license combinations before publishing a derived dataset.
