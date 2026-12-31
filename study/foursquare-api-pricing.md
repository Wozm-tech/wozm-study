# Foursquare Places API Pricing

**Price page:** [foursquare.com/pricing](https://foursquare.com/pricing/), copy dated 2026-12-30, read 2026-12-31  
**Currency:** US dollars, before tax  
**Related:** [assessment](foursquare-data-and-api-assessment.md)

## The short answer

The [open dataset](foursquare-data-extraction-plan.md) is free. WOZM needs no paid API to launch. One worthwhile purchase is a **$7.50** test to learn how many China restaurants have hours, menus and photos.

## Prices

| Calls in a month | Pro, per 1,000 | Premium, per 1,000 |
|---|---:|---:|
| 1–500 | free | $18.75 |
| 501–100,000 | $15.00 | $18.75 |
| 100,001–500,000 | $12.00 | $15.00 |
| Over 500,000 | $9.00 | $11.25 |

| Request | Tier |
|---|---|
| Search, Details, Match, Geotagging with default fields | Pro |
| The same with any premium field (hours, photos, menu, rating, price, description...) | Premium, for the whole call |
| Autocomplete | Pro. A `session_token` groups the keystrokes and the selection into one billed session; without it every request is billed |
| Photos, Tips | Premium |
| Ask | $30 Pro or $36 Premium per 1,000 |

### Free allowance: two official figures

The price page's headline says "up to 10,000 free calls on Pro endpoints". Its table, and the [notice of June 2026 changes](https://docs.foursquare.com/developer/reference/upcoming-changes), give **500**. The costs below use 500. If the 10,000 figure applies, each Pro total falls by up to $142.50. Confirm in the developer console before budgeting. No free Premium allowance was found.

## Cost by volume

Each tier's price applies only to the calls inside it. This assumes all calls fall in one month.

| Calls | Search, Details or Autocomplete (Pro) | Search or Details with premium fields, Photos, Tips (Premium) |
|---:|---:|---:|
| 1,000 | $7.50 | $18.75 |
| 10,000 | $142.50 | $187.50 |
| 50,000 | $742.50 | $937.50 |
| 100,000 | $1,492.50 | $1,875.00 |
| 500,000 | $6,292.50 | $7,875.00 |
| 1,000,000 | $10,792.50 | $13,500.00 |

Worked example, 500,000 Pro: 99,500 × $0.015 + 400,000 × $0.012 = $1,492.50 + $4,800.

Calls of the same tier add up across endpoints. 50,000 photo calls and 50,000 tip calls are 100,000 Premium calls: $1,875.

## Calls are not places

- One Search returns up to 50 places and counts as one call. The next page is another call.
- 1,000 places need at least 20 Search calls, but 1,000 Details calls.
- Asking Details for `photos` and `hours` together is one Premium call. The separate Photos endpoint is needed only for more photos or filtering.

| Task | Calls | Cost |
|---|---:|---:|
| Test premium fields on 400 China places | 400 Premium | $7.50 |
| Check all 1,726 halal candidates once | 1,726 Premium | $32.36 |
| Read all 218,079 not-closed restaurants once | 218,079 Premium | $3,646.19 |

The last two are for scale only. Pay-as-you-go customers [may not cache results](https://docs.foursquare.com/fsq-developers-places/reference/usage-guidelines.md), and the [license](https://foursquare.com/legal/terms/apilicenseagreement) grants no right to build a derivative database, so the result could not become WOZM's data.

## What live use would cost

Because results cannot be stored, every page view is a new call. These traffic levels are assumptions, not forecasts.

| Monthly visitors | Per visitor | Calls | Monthly cost |
|---:|---|---:|---:|
| 1,000 | 3 searches, 5 premium detail views | 3,000 Pro + 5,000 Premium | $37.50 + $93.75 = **$131.25** |
| 10,000 | same | 30,000 Pro + 50,000 Premium | $442.50 + $937.50 = **$1,380.00** |
| 100,000 | same | 300,000 Pro + 500,000 Premium | $3,892.50 + $7,875.00 = **$11,767.50** |

Serving the same pages from the open dataset costs nothing in license fees, only WOZM's own hosting.

## Is the free allowance enough for testing?

Yes for Pro: 500 calls cover checking Chinese search, the halal category and pagination. No for Premium: photos, hours and menus are billed from the first call, so set a small spending limit if the console offers one.

## Not found on public pages

Enterprise and flat-file prices, offline job prices, monthly minimums, and whether the free calls renew each month.
