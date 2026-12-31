# Foursquare Data and API Assessment for WOZM

**Checked:** 2026-12-31  
**Related:** [China coverage](foursquare-china-coverage.md) · [extraction plan](foursquare-data-extraction-plan.md) · [API pricing](foursquare-api-pricing.md) · [fork notes](foursquare-fork-notes.md)

## Verdict

**Use the free Open Source dataset as a seed list. Do not build WOZM on the paid API.**

1. The open dataset is legally usable: Apache-2.0 allows storing, changing and redistributing it with attribution.
2. It gives names, categories and coordinates. It does not give hours, menus, photos, reviews, ratings, descriptions, WeChat or halal status.
3. The paid API has several of those fields, but pay-as-you-go customers [may not cache results](https://docs.foursquare.com/fsq-developers-places/reference/usage-guidelines.md). WOZM could show them live, never build its own database from them.
4. Chinese is not among the API's [12 supported languages](https://docs.foursquare.com/fsq-developers-places/reference/localization.md).
5. China records are old and thin on contacts ([measured numbers](foursquare-china-coverage.md)), so owners and local contributors must supply what matters most.

## How this was checked

| Source | Status |
|---|---|
| Open dataset records | **Tested.** 847,656 China rows from the February 2025 release, extracted and analysed |
| Dataset schema, prices, API reference, terms | Read on the official sites. Prices, caching rules, API license limits, languages and the Place Match country limit were checked again against the live page text on 2026-12-31; other API details come from page summaries |
| Live API calls | **Not tested.** The API is reachable but answers `401 Invalid request token` without a key |
| Current dataset release | **Not tested.** Release `dt=2026-12-17` is listed on Hugging Face, but its files need an approved account; the portal catalog also answers 401 without a token |

## The products

| Product | What it is | Access | For WOZM |
|---|---|---|---|
| FSQ Open Source Places | 109.6 million places, monthly, Apache-2.0 | Free: Places Portal, Hugging Face (gated), Snowflake | **Yes, the seed data** |
| Categories | Hierarchy up to 6 levels, shipped with the dataset | Free, same channels | **Yes** |
| Delta files | `add` / `update` / `remove` / `merge` per place, since August 2025 | Free, listed in the Places Portal | **Yes, for updates** |
| Places API | Live search and details. Pro and Premium are price tiers, set by the fields requested | Service key, pay per call | Only small live features |
| Places Pro | Open fields plus chains, parent place, translated names (flat file) | API call or contract | Little added value |
| Places Premium | Pro plus hours, photos, tips, rating, price, menu and more | API call or contract | Useful fields, but restricted storage and unmeasured China fill rate |
| Places Flat File | Bulk Pro or Premium files | Sales contract. The [schema page](https://docs.foursquare.com/data-products/docs/places-pro-and-premium) is marked "Early Access Only" | Not now |
| Partner and Offline Job APIs | Bulk matching, and sending your own places to Foursquare | On request only | Not now |
| [Foursquare Places MCP](https://github.com/foursquare/foursquare-places-mcp) | Small connector that lets an AI assistant call the API. Contains no place data | Open source, needs a service key | [Internal experiments](foursquare-fork-notes.md) |

Two things are easy to confuse: the open dataset is a file you own a copy of, and the API is a metered service with its own contract.

## Current version and deprecated ones

| Version | Status |
|---|---|
| `places-api.foursquare.com`, header `X-Places-Api-Version: 2025-06-17` | **Current** |
| `api.foursquare.com/v3/places/...` | [Deprecated 15 May 2026](https://docs.foursquare.com/developer/reference/upcoming-changes) |
| `api.foursquare.com/v2/...` | Old. Still priced, no end date found. Do not build on it |
| Public S3 bucket for the open dataset | Retired October 2025. On 2026-12-31 it held only the license and notice files |

[Migration changes](https://docs.foursquare.com/fsq-developers-places/reference/migration-guide.md): `fsq_id` became `fsq_place_id`, `features` became `attributes`, `geocodes` became `latitude` and `longitude`, category IDs changed from integers to 24-character strings, and `Authorization: <key>` became `Authorization: Bearer <service key>`. Older tutorials will not work as written.

## Field comparison

**Open** = free dataset. **Pro / Premium** = API tier. "China fill" is measured on the 847,656 China rows; restaurants are in brackets where counted. Sources: [open schema](https://docs.foursquare.com/data-products/docs/places-os-data-schema), [API response fields](https://docs.foursquare.com/fsq-developers-places/reference/response-fields), [flat-file schema](https://docs.foursquare.com/data-products/docs/places-pro-and-premium).

| Field | Open | Pro | Premium | China fill in open data | Notes |
|---|:---:|:---:|:---:|---|---|
| Place ID | ✅ | ✅ | ✅ | 100% | `fsq_place_id`. The only API field besides photo IDs that may be stored without limit |
| Name | ✅ | ✅ | ✅ | 76% contain Chinese (84%) | One name field, no language tag. `name_translated` is in the paid flat file |
| Category | ✅ | ✅ | ✅ | 90% | Includes Halal Restaurant, Mosque, Prayer Room, Hotel, Grocery Store |
| Category hierarchy | ✅ | ✅ | ✅ | with category | Rows carry only the most specific ID |
| Address | ✅ | ✅ | ✅ | 48% (44%) | Often partial, Chinese or English |
| Province | ✅ | ✅ | ✅ | 60% | `region`, 4,160 spellings. Derive from coordinates instead |
| City | ✅ | ✅ | ✅ | 71% | `locality`, mixed cities and districts |
| District | ❌ | ❌ | ❌ | none | No dedicated field. `admin_region` is empty for China. 94% can be derived |
| Latitude / longitude | ✅ | ✅ | ✅ | 100% | Some wrong, coordinate system not stated |
| Telephone | ✅ | ✅ | ✅ | 23% (24%) | |
| Email | ✅ | ✅ | ✅ | 0.5% (0.2%) | |
| Website | ✅ | ✅ | ✅ | 7% (7%) | |
| WeChat | ❌ | ❌ | ❌ | none | In no Foursquare product |
| Social media | ✅ | ✅ | ✅ | 2–4% | Facebook, Instagram and Twitter only |
| Opening hours | ❌ | ❌ | ✅ | none | Regular hours, holiday flag, open now |
| Menu | ❌ | ❌ | ✅ | none | A URL, not dishes |
| Photos | ❌ | ❌ | ✅ | none | Also a separate endpoint |
| Description | ❌ | ❌ | ✅ | none | |
| Rating | ❌ | ❌ | ✅ | none | 0 to 10 |
| Reviews / tips | ❌ | ❌ | ✅ | none | Also a separate endpoint, up to 50 per call |
| Price | ❌ | ❌ | ✅ | none | 1 to 4 |
| Popularity | ❌ | ❌ | ✅ | none | 0 to 1, from foot traffic |
| Attributes | ❌ | ❌ | ✅ | none | Reservations, parking, wifi and similar. No halal attribute found |
| Place actions | ❌ | ❌ | ✅ | none | Delivery and reservation links |
| Closed status | ✅ | ✅ | ✅ | 1.8% closed | `date_closed` |
| Last refreshed | ✅ | ✅ | ✅ | 99.99% | `date_refreshed`. Its meaning changed in January 2025 |
| Quality flags | ✅ | ✅ | ✅ | not in the tested release | `unresolved_flags`, since June 2025 |
| Chains, parent place | ❌ | ✅ | ✅ | none | |

### Can WOZM store, show and redistribute it?

| | Open dataset | API (Pro and Premium) |
|---|---|---|
| Store in our database | **Yes** | **No** for pay-as-you-go. Only place IDs and photo IDs |
| Show on WOZM | **Yes**, with attribution | **Yes**, live, with "Powered by Foursquare" and links |
| Redistribute through our API | **Yes**, with the license and NOTICE | **No** bulk access, and no letting others extract a city or country |
| Change and combine | **Yes**, stating the changes | No right to make derivative works |

This applies to every field: a field's rights come from where it was obtained. A phone number from the open dataset can be stored; the same number from the API cannot.

Sources: [dataset NOTICE](../tools/foursquare/sample/NOTICE.txt), [usage guidelines](https://docs.foursquare.com/fsq-developers-places/reference/usage-guidelines.md), [API license agreement](https://foursquare.com/legal/terms/apilicenseagreement), [crediting policy](https://docs.foursquare.com/fsq-developers-places/reference/visual-crediting-policy.md). This is a reading of the terms, not legal advice. Chinese rules on maps, location data, personal information and religious content need local counsel; Foursquare's license does not settle them.

**What Apache-2.0 asks of WOZM:** ship the license, keep the full NOTICE text (in the API documentation if data is served by API), and say that the data was changed.

## API endpoints

Base URL `https://places-api.foursquare.com`. Every call needs `Authorization: Bearer <service key>` and `X-Places-Api-Version: 2025-06-17`. Responses are JSON. The [rate limit](https://docs.foursquare.com/fsq-developers-places/reference/rate-limits.md) is 50 requests per second across all endpoints for sandbox and pay-as-you-go, 100 for enterprise, and 1 for Ask.

| Endpoint | Method and path | Required | Returns | Tier | Useful for WOZM? |
|---|---|---|---|---|---|
| [Place Search](https://docs.foursquare.com/fsq-developers-places/reference/place-search.md) | `GET /places/search` | none; use `ll`+`radius`, `near` or `ne`+`sw`, plus `query` or `fsq_category_ids` | `results[]`, up to 50 a page, default 10 | Pro; Premium if premium fields are requested | Maybe, live lookups |
| [Place Details](https://docs.foursquare.com/fsq-developers-places/reference/place-details.md) | `GET /places/{fsq_place_id}` | ID | One place | Pro or Premium by `fields` | Yes, to sample hours, photos and menus |
| [Autocomplete](https://docs.foursquare.com/fsq-developers-places/reference/autocomplete.md) | `GET /autocomplete` | `query`, 3+ characters | `results[]` of places, searches, areas | Pro | No. The 3-character minimum suits Chinese badly |
| [Place Match](https://docs.foursquare.com/fsq-developers-places/reference/place-match.md) | `GET /places/match` | `name`, `address`, `city`, `cc` | Best match and score | Pro or Premium | **No.** Only English-speaking countries |
| [Geotagging Candidates](https://docs.foursquare.com/fsq-developers-places/reference/geotagging-candidates.md) | `GET /geotagging/candidates` | none; use `ll` | `candidates[]`, up to 50 | Pro or Premium | Low |
| [Photos](https://docs.foursquare.com/fsq-developers-places/reference/place-photos.md) | `GET /places/{id}/photos` | ID | Photo parts to build a URL, up to 50 | Premium | Live display only |
| [Tips](https://docs.foursquare.com/fsq-developers-places/reference/place-tips.md) | `GET /places/{id}/tips` | ID | Tip text and date, up to 50 | Premium | Low |
| Hours, Menus, Attributes, Place Actions | No endpoint of their own. Request through `fields` on Search or Details | | `hours`, `menu`, `attributes`, `place_actions` | Premium | Same as Details |
| Categories | No API endpoint found. Use the dataset's Categories table | | | Free | Yes |
| [Ask](https://docs.foursquare.com/fsq-developers-places/reference/ask.md) | Natural-language search | | Places | Own price | No |
| [Batch Place Match](https://docs.foursquare.com/fsq-developers-places/reference/batch-place-match-1.md) | Offline job `place_match` | `query_id`, `name`, `address`, `city`, `state`, `country` in CSV or Parquet | Parquet with a match score. **China is supported** | On request, price not published | Perhaps later, for deduplication |
| [Offline Jobs](https://docs.foursquare.com/fsq-developers-places/reference/offline-job-apis.md) | `POST /offline-jobs/initialize`, then execute, status, refresh credentials | `job_type` | Upload location and job status | On request | Only with the above |
| [Partner ingestion](https://docs.foursquare.com/fsq-developers-places/reference/partner-places-ingestion.md) | Offline job `partner_places_ingestion`; `GET /places/resolve` | Full Parquet snapshot, refreshed at least every 90 days | Match statistics | On request | Later, if WOZM wants to contribute back. It would send owners' data to Foursquare, so it needs their consent |

**Pagination:** Search returns a `link` response header with a `cursor` for the next page. Each page is another request. No page mechanism is documented for photos or tips.

### Test calls to run once a key exists

Export the key in your own shell; never write it to a file in this repository.

```bash
# 1. Does Chinese search work? (Pro)
curl -sG https://places-api.foursquare.com/places/search \
  -H "Authorization: Bearer $FOURSQUARE_SERVICE_TOKEN" \
  -H "X-Places-Api-Version: 2025-06-17" \
  --data-urlencode "query=清真" --data-urlencode "ll=23.1291,113.2644" \
  --data-urlencode "radius=10000" --data-urlencode "limit=50"

# 2. Halal Restaurant category in Guangzhou (Pro)
#    same call with: fsq_category_ids=52e81612bcbc57f1066b79ff

# 3. How complete are premium fields? (Premium, one place)
curl -sG "https://places-api.foursquare.com/places/$ID" \
  -H "Authorization: Bearer $FOURSQUARE_SERVICE_TOKEN" \
  -H "X-Places-Api-Version: 2025-06-17" \
  --data-urlencode "fields=name,hours,photos,menu,rating,description,stats"
```

Run the third call on 200 random China restaurants and 200 candidates. That is 400 Premium calls, **$7.50**, and it answers how many have hours, menus and photos.

## Is it enough as the first data provider?

| Need | Enough? |
|---|---|
| A map that is not empty in Shanghai, Guangdong and Beijing | Yes, after filtering old records |
| A map that is not empty in Ningxia, Gansu, Qinghai, Xinjiang | No |
| Contacting owners | Partly. A quarter of restaurants have a phone |
| Halal discovery | A starting list of 1,726 leads |
| Mosques | A starting list of 296 mosques and prayer rooms, clearly incomplete |
| Hours, menus, photos | No |

Overture Maps is worth a second look as a companion source: its December 2026 release has 173,376 China places, 113,606 of them from Meta, under permissive licenses and with no sign-up. Compare it with the Foursquare rows before choosing.

## What WOZM should build itself

- Halal evidence: who said it, what was checked, when it expires.
- Owner accounts, claiming, and free listings.
- WeChat contact, hours, menus and photos, with permission from owners.
- Chinese and English names as separate fields.
- Mosque and prayer facility records.
- Freshness checks and closure reports.
- Its own place ID, so Foursquare can be replaced.
