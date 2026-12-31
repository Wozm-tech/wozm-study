# WOZM Competitor Research

**Date researched:** 2026-12-31 (all products)
**Builds on:** [Competitive landscape, initial scan](competitive-landscape.md)

## 1. Main findings

1. **The gap is trust, not listings.** Several China-focused products already claim large halal directories: Mizwad claims 17,289 restaurants, Yalla China shows 2,121, and iFindChina claims 960+ places. None of the restaurant listings we read shows both a documented evidence trail and a last-checked date.
2. **Some of WOZM's planned features already exist.** Free owner listings, Chinese-language pages, ingredient scanners and taxi cards are all offered by at least one competitor. WOZM should not present these as unique.
3. **The strongest substitutes are general Chinese apps.** Guides aimed at Muslim visitors tell people to search 清真 in Dianping, Amap, Baidu Maps or Meituan. Any WOZM directory has to be better than that search.
4. **Two China products were missing from our first scan:** HalaLive (China halal guide, scanner and trade sourcing) and Qinghuo 清活 (Chinese-language halal community, shop and dating app).
5. **We found no public API or open dataset from any China-focused competitor.** Zabihah has a partner API, but it requires approval.

**Pay most attention to:** Mizwad, HalaLive, Yalla China and iFindChina as direct competitors, and Amap and Dianping as substitutes. Section 8 gives the reasons.

## 2. Method and limits

We read public websites, app-store pages, help pages and terms. We did not log in, register a business, install an app, use a Chinese phone number, or visit a venue.

| Label | Meaning |
|---|---|
| **Yes** | Seen on an official page or app-store listing |
| **Claimed** | The product says so, and we could not check it |
| **Partial** | Present, with a limit that is stated |
| **Not found** | Not on the pages we read. This does not prove that it is absent |
| **Not checked** | We have no evidence either way |
| **n/a** | Does not apply to this type of product |

Important limits:

- Pages were read through a tool that extracts and summarises text. Some were stored copies, mostly from October to December 2026. Check any detail again before relying on it publicly.
- Counts are each product's own figures. **None is an independent measure of halal places in China.**
- Findings about a listing come from one or two sample listings per product, not a full audit.
- Dianping, Meituan and Baidu Maps were assessed through app-store pages, documentation and third-party guides, not hands-on use.
- `qingzhen.com` appears in search as a national directory of halal venues and mosques with phone and address lookup. We could not open it. It needs a manual check.

## 3. How the products relate to WOZM

```mermaid
flowchart TD
    U[Muslim resident, student, trader or visitor in China]
    U --> D[Direct competitors<br/>Yalla China, iFindChina, Mizwad, HalaLive<br/>Halal in China: pre-launch]
    U --> I[Indirect competitors<br/>IslamiChina, Qinghuo, ChinaMuslimKit<br/>HalalBooking, HalalTrip, Zabihah, Muslim Pro<br/>Halal Navi, HalalNomad]
    U --> S[Substitutes<br/>Dianping, Meituan, Amap, Baidu Maps]
    W[WOZM] --> U
    W -. possible channel .-> C[WeChat Mini Programs]
    W -. possible data .-> P[Infrastructure<br/>Foursquare OS Places, Overture, OpenStreetMap, AllThePlaces]
```

| Group | Products | Why |
|---|---|---|
| **Direct** | Yalla China, iFindChina, Mizwad, HalaLive | Help Muslims find halal places in China today |
| **Direct, not launched** | Halal in China | Same proposition, but the site says it is under development |
| **Indirect, China** | IslamiChina, Qinghuo, ChinaMuslimKit | Same audience, but the core product is tours, community and shopping, or trip preparation |
| **Indirect, international** | HalalBooking, HalalTrip, Zabihah, Muslim Pro, Halal Navi, HalalNomad | Same need, with little, unclear or no mainland China focus |
| **Substitute** | Dianping, Meituan, Amap, Baidu Maps | General apps people use for the same task |
| **Channel** | WeChat Mini Programs | A place to deliver WOZM, not a rival |
| **Infrastructure** | OpenStreetMap, Overture Maps, Foursquare OS Places, AllThePlaces | Data sources, not competitors |

## 4. Comparison matrix

### 4.1 Direct competitors

| Feature | Yalla China | iFindChina | Mizwad | HalaLive | Halal in China |
|---|---|---|---|---|---|
| Website | [yallachina.com](https://yallachina.com/) | [ifindchina.com](https://ifindchina.com/) | [mizwad.app](https://mizwad.app/) | [halalive.com](https://www.halalive.com/en/download/) | [halalinchina.com](https://halalinchina.com/) |
| Main market | Arabs and foreigners in China | Foreign visitors and buyers | Muslims visiting for trade or tourism | Muslim travellers and halal importers | Visitors to China |
| China coverage | 2,121 restaurants in 262 cities shown; 1,171 are cafes | Claimed: 960+ places, 49+ cities | Claimed: 59 cities; app store says 20+ | Claimed: "100,000+" restaurants and suppliers; website lists 5 cities | None live; 44 mainland cities planned |
| Languages | Arabic, English, Chinese | English; Chinese venue details | 10, including Chinese and Arabic | iOS lists 18; website has 3 | 100+ planned |
| Restaurants | Yes | Yes | Yes | Yes | Planned |
| Mosques | Yes: 1,109 shown | Yes | Claimed: 1,280 | Yes | Not found |
| Hotels | Not found as a directory | Yes, with booking | Not found | Claimed | Not found |
| Shops | Partial: malls and marketplace | Yes: supermarkets, malls | Claimed: 2,835 halal shops | Partial: sourcing and group-buy | Not found |
| Map | Partial: separate city maps | Partial: Google and Amap links | Not checked | Yes | Not found |
| Search and filters | Province, city, cuisine, halal | City, category | Not checked | Nearby and favourites | City, distance and cuisine planned |
| Reviews | Yes | Form present; none on sample listing | Yes | Partial: community tagging | Not found |
| Photos | Yes | Yes | Yes | Not checked | Planned |
| Owner portal | Yes: free registration | Yes: free listing and claim | Not found | Not found | Planned |
| WeChat | Not found | Not found | Partial: saves videos from WeChat links | Not found | Not found |
| Halal verification | "Certified" filter: 562 of 2,121. Certifier not explained | States a tag is not proof of certification | Venue's own 清真 sign; does not certify | Says "screened"; method not explained | Plans to separate documents from declarations |
| Public API | Not found | Not found | Not found | Not found | Not found |
| Open source or data | Not found | Not found | Not found | Not found | Not found |
| Business model | Marketplace and advertising pages; fees not stated | Hotels, products, paid plan listed | Free; no purchases shown | Free app with subscriptions; trade sourcing | Not stated; advertising planned |

### 4.2 Indirect competitors focused on China

| Feature | IslamiChina | Qinghuo 清活 | ChinaMuslimKit |
|---|---|---|---|
| Website | [islamichina.com](https://islamichina.com/) | [App Store](https://apps.apple.com/cn/app/id1521435028) | [chinamuslimkit.netlify.app](https://chinamuslimkit.netlify.app/) |
| Main market | Muslim tourists | Chinese-speaking halal consumers | First-time visitors, mainly from Singapore, Malaysia and Indonesia |
| China coverage | Restaurant guides for about 36 cities; mosque pages for 44 | Not stated | 9 cities in a sample profile, possibly illustrative |
| Languages | English | Simplified Chinese | English |
| Restaurants | Yes: city articles | Partial: community food posts | Claimed |
| Mosques | Yes: city articles | Not found | Claimed |
| Hotels | Partial: article and tours | Not found | Not found |
| Shops | Not found | Yes: online halal food shop | Not found |
| Map | Not found | Not found | Not checked |
| Search and filters | City index | Partial: search mentioned in a user review | Not checked |
| Reviews | Tour testimonials only | Not found for places | Partial: traveller confirmations |
| Photos | Not checked | Partial: user posts | Not checked |
| Owner portal | Not found | Not found | Not found |
| WeChat | Not found | Not found | Partial: setup guide only |
| Halal verification | Not found | Not found | Claimed: confidence levels with listed signals and an updated date |
| Public API | Not found | Not found | Not found |
| Open source or data | Not found | Not found | Not found |
| Business model | Tour sales | Shop; in-app purchases of ¥38 to ¥298 | $19 for one year |

### 4.3 International Muslim platforms

| Feature | HalalBooking | Zabihah | HalalTrip | Muslim Pro | Halal Navi | HalalNomad |
|---|---|---|---|---|---|---|
| Website | [halalbooking.com](https://halalbooking.com/en/about) | [zabihah.com](https://www.zabihah.com/faq) | [halaltrip.com](https://halaltrip.com/about-us) | [App Store](https://apps.apple.com/app/id388389451) | [App Store](https://apps.apple.com/cn/app/halal-navi/id887385257) | [App Store](https://apps.apple.com/us/app/halalnomad/id6763205485) |
| Main market | Global hotels | 100+ countries | Global travellers | Global prayer and Quran | Japan, then Korea, Taiwan, Hong Kong | 13 cities in Asia |
| China coverage | Yes: hotel pages in several cities; total not measured | Not checked | Restaurant pages for Beijing and Shenzhen | Not checked | Hong Kong only is listed | Mainland not mentioned |
| Languages | 15 | Not stated | 5 | 22 | English | English |
| Restaurants | Partial: food near hotels | Yes | Yes | Yes: nearby | Yes: 1,000+ | Yes: 1,470+ places |
| Mosques | Not checked | Not found | Yes | Yes: prayer spaces | Yes | Not found |
| Hotels | Yes: 500,000+ claimed | Not found | Yes | Not found | Yes: 400+ | Not found |
| Shops | Not found | Not checked | Not found | Not found | Not found | Not found |
| Map | Partial: address and distances confirmed | Not checked | Yes | Yes | Yes | Yes |
| Search and filters | Detailed halal filters | Not checked | Halal status, location | Nearby | Nearby, amenities | Cuisine, name |
| Reviews | Guests who stayed | Yes: compliance reports | Not checked | Not found | Visitor reports | Community confirmations |
| Photos | Yes | Not checked | Not checked | Not found | Not checked | Not checked |
| Owner portal | Yes: add a property | Partial: free basic listing | Not found | Not found | Not found | Not found |
| WeChat | Not found | Not found | Not found | Not found | Not found | Not found |
| Halal verification | Itemised facilities; some marked "data pending" | Restaurant claims, authority declarations, reader reports | Three-letter code: assurance, kitchen, alcohol | Not found | "Halal Check" card with evidence and age | "Reported" to "Trusted", with sources |
| Public API | Not checked | Yes, by approval: free tier, or $99 a month | Not found | Not found | Not found | Not found |
| Open source or data | Not found | No: partner terms and attribution | Not found | Not found | Not found | Not found |
| Business model | Online booking; fees not stated | Free listings, paid API, shop | Travel packages and city passes | Subscription | Not checked | Free |

### 4.4 Chinese mainstream platforms

| Feature | Dianping 大众点评 | Meituan 美团 | Amap 高德地图 | Baidu Maps 百度地图 | WeChat Mini Programs |
|---|---|---|---|---|---|
| Website | [dianping.com](https://www.dianping.com/) | [meituan.com](https://www.meituan.com/) | [amap.com](https://www.amap.com/) | [App Store](https://apps.apple.com/cn/app/452186370) | [Developer site](https://developers.weixin.qq.com/miniprogram/en/introduction/widget/we-search/SERVICE.html) |
| Role | Substitute | Substitute | Substitute and map provider | Substitute and map provider | Delivery channel |
| Main market | China | China | China | China | China |
| China coverage | National; total not found | National; total not found | National; total not found | National; total not found | n/a |
| Languages | Chinese (2 scripts), English, Japanese, Korean | English menus reported by a third party | Chinese, English and 14 more, including Arabic | Chinese, English | Depends on each program |
| Restaurants | Yes | Yes | Yes, with a 清真菜馆 category | Yes | Depends |
| Mosques | Not checked | Not checked | Yes: category exists | Not checked | Depends |
| Hotels | Not checked | Not checked | Yes | Not checked | Depends |
| Shops | Partial: local services | Not checked | Not checked | Not checked | Depends |
| Map | Not checked | Not checked | Yes | Yes | Depends |
| Search and filters | 清真 keyword; cuisine filter reported | 清真 keyword reported | 清真 keyword and category | 清真 keyword reported | Depends |
| Reviews | Yes | Not checked | Ratings | Ratings reported | Depends |
| Photos | Yes | Not checked | Reported | Reported | Depends |
| Owner portal | Yes: free claim reported | Yes: shared merchant app reported | Yes: "free" in page title | Yes: merchant centre exists | n/a |
| WeChat | Mini program reported | Mini program reported | Not checked | Not checked | Native |
| Halal verification | Not found | Not found | Not found | Not found | n/a |
| Public API | Not checked | Not checked | Yes, restrictive terms | Yes; multilingual results cost extra | Platform APIs |
| Open source or data | No open data found | No open data found | No: storage restricted | No open data found | n/a |
| Business model | Deals and promotion | Delivery and deals | Commercial licences; other sources not checked | Advertising, in-app purchases | n/a |

### 4.5 Data and infrastructure

These are possible inputs for WOZM. Consumer features such as reviews, owner portals and WeChat do not apply.

| Feature | OpenStreetMap | Overture Maps Places | Foursquare OS Places | AllThePlaces |
|---|---|---|---|---|
| Website | [openstreetmap.org](https://www.openstreetmap.org/copyright/zh-CN) | [docs.overturemaps.org](https://docs.overturemaps.org/guides/places) | [docs.foursquare.com](https://docs.foursquare.com/data-products/docs/access-fsq-os-places) | Included in Overture |
| Main market | Global | Global, about 88 million places | Global | Global |
| China coverage | Not measured here | Not stated by Overture | See the separate Foursquare study | Not measured here |
| Halal signal | `diet:halal` = yes, only or no | None described | See the separate Foursquare study | Not checked |
| Photos and reviews | n/a | Not in the listed fields | See the separate Foursquare study | Not checked |
| Contact fields | Depends on contributors | Phone, email, website, social | See the separate Foursquare study | Not checked |
| Licence | ODbL: attribution and share-alike | By source: CDLA Permissive 2.0, Apache 2.0, CC0 | Apache 2.0 | CC0 1.0 |
| Update pattern | Continuous community edits | Monthly | See the separate Foursquare study | Not checked |
| Main caution | Share-alike terms; legal warnings about mapping in China | Joining it with OpenStreetMap may trigger ODbL | See the separate Foursquare study | Coverage unknown |

## 5. Product profiles

### 5.1 Direct competitors

#### Yalla China

- **Confirmed:** Its [restaurant directory](https://yallachina.com/restaurants.php) shows 2,121 entries in 262 cities. The [Chinese version](https://yallachina.com/restaurants.php?lang=zh) is real, with Chinese navigation and descriptions. The [mosque directory](https://yallachina.com/mosques.php) shows 1,109 entries. Restaurant owners can register free.
- **Strengths:** Broad scope covering food, study, jobs, housing, services and imports. It serves residents as well as tourists.
- **Weaknesses:**
  - **1,171 of the 2,121 entries (55%) are cafes.** The [first page of cafes](https://yallachina.com/restaurants.php?cz=cafe&lang=en) consists of mainstream tea and coffee chains with no halal badge.
  - The "certified" filter returns 562 entries (26%), and the [page does not say who certified them](https://yallachina.com/restaurants.php?halal=1&lang=en).
  - A [sample listing](https://yallachina.com/restaurants.php?id=r-fishawi-restaurant-yiwu) had no WeChat contact and no last-checked date.
  - The city filter shows Guangzhou under two spellings.
  - An iOS app is still [in progress](https://yallachina.com/page.php?p=app&lang=en). Android is a direct file download.
- **Lesson for WOZM:** Count halal places separately from general places, and define every label.

#### iFindChina

- **Confirmed:** Place directory with vendor accounts, hotel booking and taxi QR codes. Its [business page](https://ifindchina.com/join/) offers free English and Chinese listings, menu upload and a "免费认领" claim button.
- **Strengths:** The closest match to WOZM's free business portal. It also gives an honest warning that a halal tag ["should not be treated as proof of certification"](https://ifindchina.com/halal-restaurants-in-guangzhou/).
- **Weaknesses:**
  - Its figures conflict. It claims 960+ places in total, but city counts of 929, 194, 185 and 181 for four cities alone.
  - The [pricing page](https://ifindchina.com/pricing/) lists a $50 plan and listings that expire after 20 to 60 days, while the business page says "100% free".
  - A [sample restaurant](https://ifindchina.com/listing/huimin-muslim-restaurant-zhongshan-6th-road/) showed the same phone number as iFindChina's own contact number, so a user may not reach the restaurant.
  - That listing takes its rating, type and coordinates from Amap. We do not know whether iFindChina holds a licence for this.
  - The [menu page](https://ifindchina.com/restaurant-menus/) showed only a headphone shop.
- **Lesson for WOZM:** A free portal is not enough. Owners must actually use it, and contact details must belong to the business.

#### Mizwad

- **Confirmed:** Free on iPhone and [Android](https://mizwad.app/). The [App Store listing](https://apps.apple.com/gb/app/mizwad-halal-china-guide/id6823508327) shows eight releases, starting with version 1.0 on 5 November (year not shown), with the latest one day old when checked. It includes prayer times, qibla, a label scanner, a translator, taxi cards and trade-fair data.
- **Claimed:** 17,289 halal restaurants, 2,835 halal shops, 1,280 mosques and 59 cities.
- **Strengths:** The widest feature set and fastest release pace we saw. Ten languages. It is [open about its method](https://mizwad.app/faq/): places are listed from their own 清真 sign and are not certified.
- **Weaknesses:** No owner portal found. Corrections go through an email address. The source of the listings is not stated. The store description says 20+ cities while the website says 59. It has too few ratings to judge quality. It is aimed at traders and tourists.
- **Lesson for WOZM:** Do not compete on listing count or number of tools. Compete on evidence, corrections and owner updates.

#### HalaLive

- **Confirmed:** Published by Beijing Yuntun Technology. [Google Play](https://play.google.com/store/apps/details?id=uni.UNIE0C7771&hl=en_US) shows 5K+ downloads and a 4.0 rating from 22 reviews. The [App Store](https://apps.apple.com/ca/app/halalive-halal-guide-in-china/id6743361344) lists 18 languages and frequent updates. It has an [ingredient scanner](https://www.halalive.com/scanner).
- **Claimed:** "100,000+" halal-certified restaurants and suppliers. The [website](https://www.halalive.com/restaurants) names only Beijing, Shanghai, Guangzhou, Shenzhen and Yiwu.
- **Strengths:** A China-based company, a scanner that explains each flag, and paid options in subscriptions and trade.
- **Weaknesses:** Venues are called "screened" without an explanation. No owner portal found. A user reported SMS login failure, and the developer confirmed that some regions were affected. Its [certification page](https://www.halalive.com/certifications) covers products, not restaurants.
- **Lesson for WOZM:** Offer login that does not depend on SMS, and allow browsing without an account.

#### Halal in China

- **Confirmed:** A [temporary site](https://halalinchina.com/) for a service under development. No live listings.
- **Strengths:** Its plan is very close to WOZM's: owner-managed pages, halal documents, and a clear split between checked documents and owner declarations.
- **Weaknesses:** Nothing can be used yet.
- **Lesson for WOZM:** The evidence-based idea is not exclusive to us. Delivery speed matters. Recheck this site every month.

### 5.2 Indirect competitors focused on China

| Product | Strengths | Weaknesses | Lesson for WOZM |
|---|---|---|---|
| **[IslamiChina](https://islamichina.com/)** | Established tour agency with [restaurant](https://islamichina.com/halal-restaurants.html) and [mosque](https://islamichina.com/mosques-masjid-in-china-.html) city guides | English articles, no update dates found, built to sell tours | City and heritage guides attract visitors, but each needs a review date |
| **[Qinghuo 清活](https://apps.apple.com/cn/app/id1521435028)** | Simplified Chinese; community, halal food shop and dating; 4.8 from 83 ratings; active since 2020 | No place directory or verification found; one 2024 review says search stopped loading | Chinese-speaking Muslims are already served in part. Interview its users before assuming a gap |
| **[ChinaMuslimKit](https://chinamuslimkit.netlify.app/)** | Confidence levels based on ownership, certification, menu review and traveller reports | Operator not named; coverage unclear; $19 fee | Show the reasons behind a confidence level |

### 5.3 International Muslim platforms

| Product | Strengths | Weaknesses for China | Lesson for WOZM |
|---|---|---|---|
| **[HalalBooking](https://halalbooking.com/en/about)** | Itemised facts. A [Beijing hotel page](https://halalbooking.com/en/four-seasons-hotel-beijing/p/258824) states nearby halal food, alcohol removal, and which data is still pending | Focused on booking; we found no explanation of how facilities are checked | Show separate facts and say "not yet known" openly |
| **[Zabihah](https://www.zabihah.com/faq)** | Running since 1998; [60,000+ places](https://www.zabihah.com/developers); free listings; an API that asks partners to send back corrections | China coverage not checked | An API can bring data in as well as send it out |
| **[HalalTrip](https://halaltrip.com/about-us)** | The [clearest status code](https://www.halaltrip.com/trip-planning/nearby/restaurants/in/china) we found: who vouches, kitchen set-up and alcohol | China restaurant page links to only two cities. It says none of its listed restaurants yet names a certifier with a current certificate | Separate who vouches from what was observed |
| **[Muslim Pro](https://apps.apple.com/app/id388389451)** | Very large audience: about 603K App Store ratings | Halal places are a side feature; China quality not checked | Do not compete on prayer tools |
| **[Halal Navi](https://apps.apple.com/cn/app/halal-navi/id887385257)** | "Halal Check" card shows certification, venue statements, warnings and age of information | Covers Japan, Korea, Taiwan and Hong Kong. Some guides still recommend it for China | The best model for a WOZM place page |
| **[HalalNomad](https://apps.apple.com/us/app/halalnomad/id6763205485)** | Community trust levels, visible sources, offline use | Mainland China not mentioned | Let users confirm that a place is still open and still halal |

### 5.4 Chinese mainstream platforms

| Product | Strengths | Weaknesses for Muslim users | Lesson for WOZM |
|---|---|---|---|
| **Dianping** | Reviews, photos and prices at scale: [about 2.5 million App Store ratings, 5 interface languages](https://apps.apple.com/cn/app/app/id351091731). Guides report [清真 search and a cuisine filter](https://www.trip.com/guide/muslim-travel/how-to-find-halal-restaurants-in-china.html) | [Translation is incomplete](https://www.shenzhendecoded.com/en/guides/dianping-meituan-guide). No halal evidence labels found | Do not rebuild general reviews. Add the halal evidence it lacks |
| **Meituan** | Delivery with 清真 search | Setup can be difficult with foreign numbers; delivery addresses need Chinese | Help users with Chinese phrases instead of building delivery |
| **Amap** | [14 extra languages, including Arabic](https://multilingual.com/amap-multilingual-map-launch/); its category list has [清真菜馆, code 050121](https://i.xdc.at/assets/images/poi-data/poi-type-list.pdf) (third-party copy) | A category is not evidence. [Terms](https://lbs.amap.com/pages/terms/) restrict storing content, building databases and commercial use without a licence | Link out for navigation. Do not copy its data |
| **Baidu Maps** | [Chinese and English](https://apps.apple.com/cn/app/452186370); [place search API](https://lbsyun.baidu.com/docs/webapi?title=placev3%2Fguide%2Fwebservice-placeapiV3%2FinterfaceDocumentV3) with phone, status and address | Multilingual API results are a paid extra | Keep the map provider replaceable |
| **WeChat Mini Programs** | Guides already direct visitors to WeChat login and mini programs | Rules on eligible owners and service categories were not confirmed from official pages | Confirm the company type and category before building |

### 5.5 Data and infrastructure

- **OpenStreetMap:** The [`diet:halal` tag](https://wiki.openstreetmap.org/wiki/Key:diet%3Ahalal) records declared halal food, and does not require a certificate. The [China wiki page](https://wiki.openstreetmap.org/wiki/China) warns that private mapping without authorisation is illegal in mainland China. Data is under [ODbL](https://www.openstreetmap.org/copyright/zh-CN), so keep it separate from other sources until counsel has reviewed the share-alike terms.
- **Overture Maps:** [Monthly releases](https://docs.overturemaps.org/guides/places) with contact fields and a confidence score. [Licences vary by source](https://docs.overturemaps.org/attribution). China coverage should be counted before any decision.
- **Foursquare OS Places:** Covered by the separate Foursquare study.
- **AllThePlaces:** CC0 data that is included in Overture. No need to import it separately at first.

## 6. What competitors do well, and what is weak

| Already offered well | By |
|---|---|
| Prayer times, qibla and duas | Muslim Pro, Mizwad, HalalTrip |
| Ingredient scanning, by their own descriptions | Mizwad, HalaLive |
| Navigation and general reviews in China | Amap, Baidu Maps, Dianping |
| Chinese address or taxi cards | Mizwad, iFindChina |
| Structured halal evidence, outside mainland China | Halal Navi, HalalTrip, HalalNomad |
| Hotel facility filters | HalalBooking |
| Free owner listing | iFindChina, Yalla China |

| Missing or weak in China-focused products | Evidence |
|---|---|
| Clear meaning of "certified", "trusted" or "screened" | Yalla China, iFindChina and HalaLive use these terms without a method |
| Last-checked date on each listing | Not on the sample Yalla China or iFindChina listings |
| Reliable business contact | iFindChina sample shows the platform's own number |
| WeChat contact for a business | Not on either sample listing |
| Halal-only counts | Yalla China mixes in mainstream drinks chains |
| Public API or open data | Not found in any China-focused product |
| Structured corrections | Mizwad uses email; Yalla China has a report link |

## 7. Problems specific to Muslims living in China

| Problem | Evidence | Confidence |
|---|---|---|
| 清真 signs are hard to interpret | [Guides](https://chinaneighbor.com/guide/healthcare/halal-food-china/) report no single national logo and uneven local enforcement | Medium |
| Rules are local | [Shanghai's regulation](https://mzzj.sh.gov.cn/cmsres/ed/edf6b90c749a4ab1b4e3c7b74a40ba74/8a20db6dfc43746fc8dc6949191d444b.pdf) requires an official 清真 plate, controlled ingredients and separate equipment. Other cities need their own check | High for Shanghai |
| Hidden pork, lard and cooking wine | Reported by [several](https://chinasurvivalkit.com/blog/halal-food-guide-china-2025) [guides](https://hellochinatransfer.com/how-to-find-halal-food-in-china/) | Medium |
| Results are better in Chinese than English | [Trip.com guide](https://www.trip.com/guide/muslim-travel/how-to-find-halal-restaurants-in-china.html) | Medium |
| Foreign phone numbers cause login problems | [Dianping and Meituan guide](https://www.shenzhendecoded.com/en/guides/dianping-meituan-guide), HalaLive review | Medium |
| Residents, students and workers have different needs from tourists | Most products we read target visitors or traders. **We did not find good direct research on residents** | Low: needs interviews |

**Legal point that affects features.** China's [rules on internet religious information](https://www.cac.gov.cn/2021-12/20/c_1641594960049078.htm) require a licence to provide such services. Article 6 bars foreign organisations, foreign individuals, and organisations they set up in China from providing them. Whether mosque listings, prayer times or duas fall within these rules is a question for Chinese counsel. Until that is answered, food and place facts are the safer starting point.

## 8. Which competitors matter most

| Priority | Product | Reason | What to watch |
|---|---|---|---|
| 1 | **Amap and Dianping** | The default way to search 清真 in China, now with more languages | Halal attributes or labels |
| 2 | **Mizwad** | Largest specific restaurant claim, broad features and fast releases | Owner portal, Chinese-speaking users, data source |
| 3 | **HalaLive** | China-based company with a scanner, subscriptions and trade services | Restaurant evidence, merchant tools |
| 4 | **Yalla China** | Closest to a full "life in China" platform, with a Chinese version | Label definitions, iOS launch |
| 5 | **iFindChina** | Closest to WOZM's free owner portal | Real owner adoption |
| Watch | **Halal in China, Qinghuo** | Similar evidence plan; existing Chinese-speaking audience | Launch; move into place listings |

## 9. The 10 most important opportunities

Ordered by importance. "Already exists" shows where WOZM would not be first.

| # | Opportunity | Already exists? | What WOZM should do |
|---|---|---|---|
| 1 | **Evidence on every listing** | Partly: Halal Navi, HalalTrip and HalalNomad outside or barely in mainland China; ChinaMuslimKit claims it; Halal in China plans it | Show who made the claim, what was checked, what was not, and the date |
| 2 | **Use local official 清真 plates as evidence** | Not found in any product reviewed | Record issuer, number, scope and expiry. Start with cities whose rules are confirmed |
| 3 | **Freshness and corrections** | Partly: Halal Navi, HalalNomad; Mizwad by email | One-tap "still open", "still halal" and "wrong information", with a visible last-checked date |
| 4 | **Free listings that owners really maintain** | Yes: iFindChina, Yalla China | Win on ease: Chinese form, a few minutes to complete, reminders to reconfirm, no expiry fee |
| 5 | **WeChat contact and sharing** | Not found on the sample listings | Owner-approved WeChat contact or QR code, and pages that share well in WeChat |
| 6 | **Chinese-first experience for residents** | Partly: Yalla China has Chinese pages; Qinghuo is Chinese-only community | Design in Chinese first, for families, students and workers. Validate with interviews |
| 7 | **Separate facts instead of one halal label** | Yes for hotels: HalalBooking; for restaurants: HalalTrip | Show pork, alcohol, kitchen, meat source and staff statement as separate fields |
| 8 | **Food understanding that admits uncertainty** | Yes: Mizwad and HalaLive scanners | Start with a sourced Chinese ingredient glossary and phrase cards to show staff. Scanner later |
| 9 | **Open place data with source and licence** | Not found in China-focused products; Zabihah's API is restricted | Publish only records that WOZM may share. Keep each source separate |
| 10 | **Community contributions with accountability** | Partly: HalaLive tagging, HalalNomad trust levels | Trusted local reviewers by city, clear status levels, and an appeal route for owners |

## 10. What WOZM should build itself

No provider or competitor we reviewed supplies these for mainland China in a form WOZM could reuse:

1. The evidence record: claim, proof, reviewer, scope and expiry.
2. The owner portal and claim process.
3. Community reports, corrections and moderation.
4. Owner-approved WeChat contacts.
5. The Chinese food and ingredient glossary.
6. City-by-city rules for 清真 plates.

Use existing services for navigation, general reviews, delivery, hotel booking and prayer tools.

**Suggested first release:** one or two cities, a small set of checked restaurants, and the full evidence card. A few hundred well-checked places would test WOZM's main difference better than thousands of unchecked ones. This is our judgement, not a research finding.

## 11. Open checks

1. Install Mizwad and HalaLive, and compare 20 known restaurants in Guangzhou and Yiwu.
2. Search 清真 in Dianping, Meituan, Amap and Baidu Maps for the same places.
3. Register a test business with iFindChina and Yalla China, with the team's approval.
4. Open `qingzhen.com` and search WeChat for 清真 mini programs. WeChat could not be searched from here, so **there may be Chinese-only competitors we have not seen**.
5. Interview Chinese-speaking and foreign Muslim residents separately.
6. Ask Chinese counsel about religious information, mapping, WeChat categories and foreign ownership.
7. Confirm the current halal food rules in each launch city. The Shanghai text dates from 2001 and may have been amended.
