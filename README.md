# WOZM — Muslim Life in China

**Repository:** [Wozm-tech/wozm-study](https://github.com/Wozm-tech/wozm-study)  
**Stage:** Research and product discovery  
**Working language:** English  
**Initial market:** China  
**Primary interface language:** Simplified Chinese  
**Secondary interface language:** English

## What is WOZM?

WOZM is a proposed digital platform to help Muslims live, study, work, and travel in China. It brings together useful places, practical local knowledge, food and language tools, community resources, and reusable open data.

The goal is not to build only another halal restaurant directory. WOZM aims to become a trusted, Chinese-first guide to Muslim life in China, supported by a business portal and an open data layer.

## Product pillars

1. **Discover:** Find restaurants, mosques, hotels, shops, and useful services by province, city, category, map, and search.
2. **Understand:** Learn about Chinese food, ingredients, labels, and everyday phrases through practical language tools.
3. **Settle in:** Access city guides for students, workers, residents, and visitors.
4. **Connect:** Help people discover public community resources and events while protecting personal privacy.
5. **Build on open data:** Provide reusable datasets and APIs where source licenses, privacy, and local rules permit.

## Core experience

A user can start with a search or a map of China, select a province and city, choose a service category, and view relevant places on a map and in a list. Each place should show its location, contact options, opening information when available, relevant facilities, source, and last verification date.

Businesses should be able to create and maintain a basic listing through a self-service portal. Basic participation is intended to be free. Submissions should be reviewed and clearly labeled so that an unverified listing is never presented as certified.

## Repository structure

- `study/` — product research, concept, competitive landscape, open-data strategy, trust principles, and roadmap.

## Important principles

- Do not label a business or product “halal verified” without suitable evidence and a defined verification process.
- Separate factual attributes (for example, “does not serve alcohol”) from religious certification or broader claims.
- Keep source, license, provenance, and last-checked information for every imported record.
- Do not publish private user information or sensitive community information in open datasets.
- Treat China-specific legal, platform, mapping, data, and religious-content requirements as launch blockers to review with qualified local counsel.
- Keep the platform modular so that additional countries and languages can be considered later.

## Foursquare research

- [Data and API assessment](study/foursquare-data-and-api-assessment.md)
- [China coverage](study/foursquare-china-coverage.md)
- [Data extraction plan](study/foursquare-data-extraction-plan.md)
- [API pricing](study/foursquare-api-pricing.md)
- [Fork notes](study/foursquare-fork-notes.md)
- [Research scripts, coverage tables and a small data sample](tools/foursquare/README.md) (not application code)

## Current status

This repository records the initial concept and research direction. It is not a production specification, legal opinion, or confirmation that any external dataset is complete or approved for use. Research findings and source terms must be revalidated before implementation.
