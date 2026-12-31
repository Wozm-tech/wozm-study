# Foursquare Coverage in China

**Measured:** 2026-12-31, on real records  
**Dataset:** FSQ Open Source Places, release **2025-02-06** (Apache-2.0)  
**Related:** [data and API assessment](foursquare-data-and-api-assessment.md) · [extraction plan](foursquare-data-extraction-plan.md)

## Summary

- Foursquare has **847,656** places with `country = 'CN'`, of which **832,110** are not marked closed.
- **221,795** are restaurants. Only **52,207 (24%)** have a phone number and **15,487 (7%)** a website.
- **1,726** are *potential* halal candidates. Only **247** have a phone number, so nearly all need field or desk verification.
- The data is old. Half of all China places were last refreshed before 30 July 2018, and only 137,321 (16%) are both open and refreshed in the year before the release.
- Coverage follows where Foursquare users travelled: Shanghai, Guangdong and Beijing hold 43% of all places. Ningxia has 2,275 and Linxia prefecture 240.

## Which release this is, and why

These counts are nearly two years old. The current release is December 2026 (109,573,356 places worldwide, [release notes](https://docs.foursquare.com/data-products/docs/fsq-os-places-release-notes)), but it needs a Places Portal token or an approved Hugging Face account, and neither was available. The February 2025 release is the newest one found with open access, in a [public copy published by Fused](https://source.coop/fused/fsq-os-places) under the same Apache-2.0 license.

| Check | Result |
|---|---|
| Worldwide rows in the copy | 103,555,433, against 104,635,092 in the official notes for that release. The copy is about 1% smaller; the cause is not documented. Rows without coordinates may have been dropped, so the China total could be slightly low. |
| Change since then | Unknown for China as a whole. Foursquare's notes list China once, with 3,327 new places in the September 2026 release. |
| Newer partial evidence | Overture Maps' [December 2026 release](https://docs.overturemaps.org/guides/places) carries 30,249 China places sourced from Foursquare. 2,487 of those are not in the February 2025 data. Overture filters its input, so this is not a Foursquare total. |

Do not quote 847,656 as the current figure. Rerun [the scripts](../tools/foursquare/) once a token exists.

## Headline counts

| # | Measure | Count | Share of all |
|---:|---|---:|---:|
| 1 | Places in China | 847,656 | 100% |
| 2 | Restaurants (`Dining and Drinking > Restaurant` and below) | 221,795 | 26.2% |
| 3 | Hotels (`Lodging > Hotel` and below) | 115,382 | 13.6% |
| 4 | Grocery stores | 2,332 | 0.3% |
| 5 | Supermarkets | 3,244 | 0.4% |
| 6 | Shopping locations (all `Retail`) | 70,590 | 8.3% |
| 7 | Food and dining (all `Dining and Drinking`) | 305,246 | 36.0% |
| 8 | With a telephone number | 196,280 | 23.2% |
| 9 | With a website | 57,605 | 6.8% |
| 10 | With an email address | 4,512 | 0.5% |
| 11 | With coordinates | 847,656 | 100% |
| 12 | Refreshed in the 12 months before the release | 138,412 | 16.3% |
| 13 | Marked closed | 15,546 | 1.8% |
| 14 | With unresolved quality flags | Not measurable | The `unresolved_flags` field was added in June 2025 |

A place can have several categories, so category counts overlap. 82,766 places have no category.

### Restaurants in detail

| | All | Not marked closed |
|---|---:|---:|
| Restaurants | 221,795 | 218,079 |
| With phone | 52,207 | 51,008 |
| With website | 15,487 | 15,057 |
| With street address | 98,313 | 95,538 |
| With Chinese characters in the name | 186,602 | 184,173 |
| Refreshed in the last 12 months | 37,816 | 37,509 |

Photos, opening hours, menus, ratings and descriptions are not in this dataset, so there is no China count for any of them. Counting them would take a Premium API sample.

### Last refresh

| Year of `date_refreshed` | Places |
|---|---:|
| 2009–2014 | 201,204 |
| 2015–2019 | 348,799 |
| 2020–2023 | 152,740 |
| 2024 | 116,750 |
| 2025 (to 6 February) | 28,078 |
| Missing | 85 |

## Largest categories

| Category | Places |
|---|---:|
| Travel and Transportation > Lodging > Hotel | 114,752 |
| Dining and Drinking > Restaurant > Asian Restaurant > Chinese Restaurant | 62,037 |
| Dining and Drinking > Cafe, Coffee, and Tea House > Café | 18,917 |
| Dining and Drinking > Cafe, Coffee, and Tea House > Coffee Shop | 18,218 |
| Dining and Drinking > Restaurant > Asian Restaurant | 14,878 |
| Dining and Drinking > Restaurant > Fast Food Restaurant | 14,571 |
| Dining and Drinking > Restaurant | 14,140 |
| Business and Professional Services > Office | 14,119 |
| Community and Government > Residential Building > Apartment or Condo | 13,119 |
| Travel and Transportation > Lodging > Hostel | 12,244 |
| Dining and Drinking > Restaurant > Asian Restaurant > Japanese Restaurant | 11,599 |
| Landmarks and Outdoors > Structure | 10,570 |
| Business and Professional Services > Factory | 9,672 |
| Dining and Drinking > Restaurant > Asian Restaurant > Noodle Restaurant | 9,311 |
| Business and Professional Services > Financial Service > Banking and Finance > Bank | 8,317 |
| Dining and Drinking > Restaurant > Asian Restaurant > Hotpot Restaurant | 8,147 |
| Dining and Drinking > Restaurant > BBQ Joint | 7,931 |
| Dining and Drinking > Restaurant > Asian Restaurant > Chinese Restaurant > Cantonese Restaurant | 7,267 |
| Retail > Shopping Mall | 7,138 |
| Dining and Drinking > Bakery | 6,954 |

All 998 categories are in [by_category.csv](../tools/foursquare/coverage/by_category.csv).

## By province

Provinces, cities and districts were assigned by coordinates, not by the dataset's own text. The `region` field is empty on 40% of rows and has 4,160 different spellings: Shanghai alone appears as `Shanghai`, `上海市`, `上海`, `Shanghai Shi`, `Shang Hai Shi`, `SHA` and others.

| Province | Places | Restaurants | Hotels | Shopping | Phone | Website | Open, refreshed in 12 mo | Mosques | Halal candidates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Shanghai 上海市 | 132,862 | 42,062 | 4,871 | 14,003 | 28,500 | 12,841 | 25,319 | 10 | 219 |
| Guangdong 广东省 | 128,989 | 40,764 | 13,029 | 10,081 | 25,430 | 7,410 | 23,350 | 29 | 282 |
| Beijing 北京市 | 103,467 | 31,234 | 4,808 | 9,215 | 19,383 | 7,364 | 18,979 | 25 | 272 |
| Zhejiang 浙江省 | 65,857 | 15,901 | 8,559 | 4,865 | 14,813 | 4,889 | 9,449 | 6 | 100 |
| Jiangsu 江苏省 | 62,070 | 16,384 | 8,246 | 5,178 | 15,169 | 4,819 | 9,361 | 16 | 93 |
| Sichuan 四川省 | 35,349 | 8,759 | 7,270 | 2,385 | 9,060 | 1,883 | 5,362 | 8 | 41 |
| Fujian 福建省 | 27,950 | 6,540 | 3,476 | 2,023 | 5,501 | 1,653 | 4,049 | 5 | 46 |
| Shandong 山东省 | 27,145 | 5,765 | 6,472 | 2,227 | 7,769 | 1,833 | 3,400 | 10 | 33 |
| Liaoning 辽宁省 | 20,923 | 5,225 | 3,530 | 2,008 | 6,019 | 1,579 | 2,429 | 6 | 34 |
| Hubei 湖北省 | 19,566 | 3,916 | 4,156 | 1,549 | 5,390 | 1,515 | 2,654 | 3 | 22 |
| Yunnan 云南省 | 18,888 | 3,799 | 4,482 | 1,242 | 4,259 | 563 | 3,652 | 18 | 56 |
| Hunan 湖南省 | 17,687 | 3,780 | 4,085 | 1,241 | 4,877 | 902 | 2,712 | 4 | 9 |
| Guangxi 广西壮族自治区 | 16,918 | 3,473 | 3,186 | 1,247 | 4,070 | 780 | 1,936 | 5 | 18 |
| Shaanxi 陕西省 | 15,952 | 3,537 | 3,477 | 1,235 | 4,644 | 1,037 | 2,135 | 19 | 80 |
| Chongqing 重庆市 | 15,563 | 3,963 | 3,095 | 1,226 | 4,248 | 898 | 2,092 | 2 | 4 |
| Anhui 安徽省 | 14,073 | 2,495 | 3,413 | 1,152 | 4,086 | 766 | 1,831 | 5 | 5 |
| Henan 河南省 | 13,841 | 2,101 | 4,007 | 1,001 | 4,473 | 769 | 1,365 | 9 | 22 |
| Hebei 河北省 | 12,453 | 1,739 | 4,118 | 930 | 3,994 | 792 | 1,690 | 9 | 17 |
| Tianjin 天津市 | 12,201 | 3,662 | 1,010 | 1,104 | 3,328 | 1,179 | 1,511 | 12 | 47 |
| Outside the 31 provinces used | 10,736 | 3,103 | 216 | 1,451 | 1,667 | 575 | 3,154 | 3 | 2 |
| Jiangxi 江西省 | 9,189 | 1,334 | 3,144 | 489 | 2,792 | 377 | 1,083 | 1 | 6 |
| Xinjiang 新疆维吾尔自治区 | 8,343 | 1,474 | 1,470 | 646 | 1,361 | 301 | 1,317 | 31 | 62 |
| Hainan 海南省 | 8,181 | 1,992 | 1,550 | 612 | 1,730 | 410 | 1,625 | 5 | 23 |
| Heilongjiang 黑龙江省 | 8,048 | 1,592 | 2,137 | 679 | 2,559 | 490 | 1,065 | 8 | 18 |
| Shanxi 山西省 | 7,373 | 1,031 | 2,411 | 547 | 2,230 | 438 | 875 | 3 | 8 |
| Jilin 吉林省 | 7,181 | 1,692 | 1,604 | 645 | 1,769 | 482 | 916 | 1 | 7 |
| Inner Mongolia 内蒙古自治区 | 6,488 | 1,010 | 1,922 | 421 | 1,716 | 294 | 727 | 8 | 10 |
| Guizhou 贵州省 | 6,228 | 1,024 | 1,871 | 385 | 1,809 | 223 | 998 | 1 | 6 |
| Gansu 甘肃省 | 5,659 | 920 | 1,689 | 342 | 1,654 | 215 | 910 | 11 | 74 |
| Tibet 西藏自治区 | 3,262 | 561 | 531 | 164 | 531 | 131 | 741 | 2 | 10 |
| Qinghai 青海省 | 2,939 | 491 | 814 | 147 | 744 | 95 | 440 | 15 | 63 |
| Ningxia 宁夏回族自治区 | 2,275 | 472 | 733 | 150 | 705 | 102 | 194 | 6 | 37 |

The group outside the 31 provinces has 10,736 places. About 10,300 of them are in Macau, coded as `CN`; the rest are at sea or on a border. Hong Kong and Taiwan have their own country codes in the dataset and are not counted here.

## Priority cities

| Place | Places | Restaurants | Hotels | Shopping | Phone | Website | Open, refreshed in 12 mo | Mosques | Halal candidates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Guangzhou 广州市 | 44,543 | 14,097 | 3,179 | 3,754 | 8,954 | 2,709 | 7,451 | 23 | 133 |
| Shenzhen 深圳市 | 41,240 | 14,398 | 2,724 | 3,466 | 7,044 | 2,763 | 9,673 | 5 | 101 |
| Yiwu 义乌市 (county-level city) | 2,299 | 573 | 243 | 196 | 364 | 114 | 335 | 0 | 20 |
| Shanghai 上海市 | 132,862 | 42,062 | 4,871 | 14,003 | 28,500 | 12,841 | 25,319 | 10 | 219 |
| Beijing 北京市 | 103,467 | 31,234 | 4,808 | 9,215 | 19,383 | 7,364 | 18,979 | 25 | 272 |
| Xi'an 西安市 | 11,409 | 3,069 | 1,708 | 971 | 3,099 | 866 | 1,635 | 16 | 73 |
| Urumqi 乌鲁木齐市 | 2,423 | 578 | 455 | 262 | 619 | 139 | 288 | 12 | 27 |
| Yinchuan (Ningxia) 银川市 | 1,585 | 393 | 406 | 118 | 493 | 83 | 119 | 4 | 24 |
| Wuzhong (Ningxia) 吴忠市 | 165 | 19 | 85 | 5 | 69 | 3 | 12 | 1 | 3 |
| Lanzhou 兰州市 | 1,931 | 434 | 438 | 149 | 551 | 126 | 316 | 2 | 42 |
| Xining 西宁市 | 1,356 | 281 | 418 | 92 | 470 | 65 | 151 | 14 | 35 |
| Linxia 临夏回族自治州 | 240 | 44 | 77 | 9 | 60 | 2 | 21 | 4 | 5 |
| Kashgar 喀什地区 | 661 | 130 | 111 | 56 | 86 | 18 | 169 | 7 | 5 |
| Kunming 昆明市 | 6,642 | 1,692 | 969 | 578 | 1,282 | 380 | 1,143 | 7 | 19 |
| Zhengzhou 郑州市 | 5,585 | 1,094 | 899 | 453 | 1,437 | 400 | 508 | 3 | 8 |

## Top 30 cities

| City | Province | Places | Restaurants | Hotels | Shopping | Phone | Website | Open, refreshed in 12 mo | Mosques | Halal candidates |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 上海市 | Shanghai | 132,862 | 42,062 | 4,871 | 14,003 | 28,500 | 12,841 | 25,319 | 10 | 219 |
| 北京市 | Beijing | 103,467 | 31,234 | 4,808 | 9,215 | 19,383 | 7,364 | 18,979 | 25 | 272 |
| 广州市 | Guangdong | 44,543 | 14,097 | 3,179 | 3,754 | 8,954 | 2,709 | 7,451 | 23 | 133 |
| 深圳市 | Guangdong | 41,240 | 14,398 | 2,724 | 3,466 | 7,044 | 2,763 | 9,673 | 5 | 101 |
| 杭州市 | Zhejiang | 28,601 | 8,050 | 2,604 | 2,204 | 6,258 | 2,530 | 4,035 | 3 | 45 |
| 成都市 | Sichuan | 23,053 | 6,938 | 3,299 | 1,776 | 5,461 | 1,522 | 3,795 | 4 | 31 |
| 苏州市 | Jiangsu | 19,066 | 5,629 | 1,994 | 1,541 | 4,188 | 1,535 | 3,372 | 4 | 21 |
| 南京市 | Jiangsu | 18,432 | 5,321 | 1,569 | 1,487 | 4,317 | 1,364 | 2,505 | 8 | 54 |
| 重庆市 | Chongqing | 15,563 | 3,963 | 3,095 | 1,226 | 4,248 | 898 | 2,092 | 2 | 4 |
| 武汉市 | Hubei | 12,480 | 3,145 | 1,411 | 1,063 | 2,836 | 1,191 | 1,876 | 2 | 19 |
| 厦门市 | Fujian | 12,451 | 3,521 | 944 | 1,010 | 2,082 | 707 | 1,894 | 3 | 35 |
| 天津市 | Tianjin | 12,201 | 3,662 | 1,010 | 1,104 | 3,328 | 1,179 | 1,511 | 12 | 47 |
| 西安市 | Shaanxi | 11,409 | 3,069 | 1,708 | 971 | 3,099 | 866 | 1,635 | 16 | 73 |
| 东莞市 | Guangdong | 10,942 | 3,641 | 1,618 | 748 | 2,193 | 486 | 1,038 | 0 | 12 |
| 宁波市 | Zhejiang | 10,601 | 2,613 | 1,074 | 897 | 2,346 | 895 | 1,442 | 2 | 17 |
| 大连市 | Liaoning | 9,454 | 2,881 | 919 | 827 | 2,009 | 646 | 1,266 | 0 | 9 |
| 长沙市 | Hunan | 9,247 | 2,617 | 1,138 | 756 | 2,118 | 627 | 1,434 | 4 | 2 |
| 青岛市 | Shandong | 8,473 | 2,420 | 992 | 751 | 1,835 | 625 | 1,215 | 2 | 7 |
| 沈阳市 | Liaoning | 6,885 | 1,798 | 815 | 836 | 2,124 | 702 | 751 | 3 | 17 |
| 昆明市 | Yunnan | 6,642 | 1,692 | 969 | 578 | 1,282 | 380 | 1,143 | 7 | 19 |
| 无锡市 | Jiangsu | 6,396 | 1,699 | 881 | 561 | 1,675 | 589 | 1,038 | 1 | 4 |
| 佛山市 | Guangdong | 6,336 | 1,909 | 796 | 494 | 1,416 | 386 | 1,016 | 1 | 11 |
| 福州市 | Fujian | 6,191 | 1,468 | 591 | 460 | 1,457 | 532 | 897 | 1 | 7 |
| 南宁市 | Guangxi | 6,189 | 1,534 | 518 | 613 | 1,443 | 472 | 662 | 2 | 5 |
| 珠海市 | Guangdong | 5,809 | 1,938 | 588 | 420 | 1,001 | 315 | 943 | 0 | 10 |
| 郑州市 | Henan | 5,585 | 1,094 | 899 | 453 | 1,437 | 400 | 508 | 3 | 8 |
| 合肥市 | Anhui | 5,364 | 1,175 | 653 | 642 | 1,411 | 441 | 661 | 1 | 3 |
| 济南市 | Shandong | 4,949 | 1,247 | 861 | 426 | 1,550 | 427 | 636 | 3 | 7 |
| 温州市 | Zhejiang | 4,903 | 1,034 | 658 | 316 | 1,146 | 353 | 652 | 0 | 4 |
| 哈尔滨市 | Heilongjiang | 4,865 | 1,237 | 880 | 414 | 1,423 | 347 | 764 | 5 | 14 |

[All cities](../tools/foursquare/coverage/by_city.csv)

## Districts in six cities (four largest each)

| City | District | Places | Restaurants | Hotels | Phone | Halal candidates |
|---|---|---:|---:|---:|---:|---:|
| 广州市 | 天河区 | 14,088 | 4,766 | 636 | 2,708 | 32 |
| 广州市 | 越秀区 | 9,215 | 3,119 | 413 | 2,022 | 52 |
| 广州市 | 海珠区 | 5,564 | 1,849 | 272 | 1,199 | 12 |
| 广州市 | 番禺区 | 4,312 | 1,282 | 499 | 771 | 3 |
| 深圳市 | 南山区 | 12,737 | 4,571 | 419 | 1,675 | 31 |
| 深圳市 | 福田区 | 9,576 | 3,748 | 370 | 1,768 | 29 |
| 深圳市 | 宝安区 | 5,404 | 1,611 | 493 | 834 | 6 |
| 深圳市 | 罗湖区 | 5,232 | 2,045 | 362 | 1,159 | 17 |
| 上海市 | 浦东新区 | 26,504 | 7,952 | 1,271 | 5,049 | 49 |
| 上海市 | 黄浦区 | 20,169 | 6,896 | 484 | 4,441 | 43 |
| 上海市 | 徐汇区 | 17,290 | 5,172 | 368 | 3,881 | 24 |
| 上海市 | 长宁区 | 13,921 | 5,022 | 261 | 2,766 | 17 |
| 北京市 | 朝阳区 | 43,579 | 14,759 | 1,157 | 7,565 | 93 |
| 北京市 | 海淀区 | 20,169 | 5,785 | 579 | 3,508 | 64 |
| 北京市 | 东城区 | 12,812 | 4,024 | 595 | 2,729 | 36 |
| 北京市 | 西城区 | 7,963 | 2,515 | 393 | 1,835 | 43 |
| 西安市 | 雁塔区 | 3,866 | 1,240 | 377 | 966 | 24 |
| 西安市 | 碑林区 | 2,350 | 678 | 258 | 646 | 13 |
| 西安市 | 莲湖区 | 1,028 | 335 | 131 | 260 | 19 |
| 西安市 | 未央区 | 1,018 | 213 | 261 | 330 | 1 |
| 乌鲁木齐市 | 天山区 | 752 | 239 | 90 | 156 | 16 |
| 乌鲁木齐市 | 新市区 | 646 | 112 | 145 | 154 | 4 |
| 乌鲁木齐市 | 沙依巴克区 | 495 | 143 | 86 | 142 | 5 |
| 乌鲁木齐市 | 水磨沟区 | 244 | 51 | 45 | 80 | 2 |

District assignment works for 94% of places. [All districts](../tools/foursquare/coverage/by_district.csv)

## Halal restaurant discoverability

> A candidate is a lead to check. Nothing here says that a restaurant is halal.

### What can be searched

| Question | Finding |
|---|---|
| Are Chinese names searchable? | Yes in the dataset: 76% of places have Chinese characters in `name`. There is one name field, so Chinese and English are mixed (`KFC 肯德基`) and there is no language tag. |
| Does the taxonomy identify Muslim restaurants? | Partly. `Halal Restaurant` (`52e81612bcbc57f1066b79ff`) has 936 places. |
| Do names help? | Yes. 790 candidates were found only by name, because their category is generic or something else such as `Ramen Restaurant`. |
| Do descriptions and attributes help? | No. The open dataset has neither. |
| Can it be filtered by province and city? | Yes, after the coordinate step above. |

### Keyword hits

| Keyword in name | All places | Dining or uncategorised |
|---|---:|---:|
| 清真 | 811 | 599 |
| 清真餐厅 | 61 | 51 |
| 清真饭店 | 15 | 15 |
| 穆斯林 | 99 | 82 |
| 穆斯林餐厅 | 33 | 33 |
| Halal | 202 | 200 |
| Muslim | 288 | 267 |
| Muslim Restaurant | 111 | 110 |
| 兰州拉面 | 539 | 537 |
| 兰州牛肉面 | 145 | 145 |
| Lanzhou | 266 | 198 |

Most hits for 清真 outside dining are mosques (清真寺), which is why non-dining categories are left out.

### Potential candidates

Rule: the category is `Halal Restaurant`, **or** the name contains 清真, 穆斯林, 伊斯兰, halal, muslim, moslem or حلال; **and** the place is in dining or has no category.

| Found by | Places | Phone | Website | Email | Chinese name | Address | Refreshed in 12 mo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Category only | 625 | 119 | 10 | 0 | 478 | 294 | 167 |
| Name only | 790 | 98 | 3 | 2 | 609 | 302 | 105 |
| Both | 311 | 30 | 1 | 0 | 145 | 126 | 66 |
| **Total** | **1,726** | **247** | **14** | **2** | **1,232** | **722** | **338** |

All 1,726 have coordinates. None has a description. 1,717 are not marked closed, and 91 have no category.

A further **2,222** places match only by association: a Lanzhou noodle name, or the `Xinjiang Restaurant` category. They are **not** counted as candidates, because a cuisine is not evidence of halal practice. They can form a second, lower-priority list.

### WOZM classifications

| Classification | Evidence required | What Foursquare supplies |
|---|---|---|
| Potential halal candidate | Category or name match | 1,726 places |
| Owner-claimed halal | Statement by a verified owner | None |
| Community-reported | Dated report by a user | None |
| Independently reviewed | Reviewer, checklist and date | None |
| Certified | Certificate, issuer and validity | None |

### Verification workload

- Every one of the 1,726 needs checking for three things: does it still exist, is the contact right, and what is the halal evidence.
- Start with the **338** refreshed in the last year.
- **1,479 (86%)** have no phone, so they need a local map lookup or a visit first.
- 272 are in Beijing, 219 in Shanghai, 133 in Guangzhou, 101 in Shenzhen and 73 in Xi'an. Those five cities hold 46% of the list.
- The list is far from complete. It finds 24 candidates in Yinchuan and 5 in Linxia prefecture, both with large Hui Muslim communities.

## Data quality seen in the records

- **Wrong positions.** Two records named 大雁塔 (Giant Wild Goose Pagoda, Xi'an) sit about 5 km from the pagoda.
- **Mixed coordinate systems.** Landmark records suggest some points use WGS-84 and others the offset GCJ-02 system used by Chinese maps, a difference of several hundred metres. This was a look at a handful of landmarks, not a full test. The dataset has no field that says which one applies.
- **Few closures recorded.** 1.8% marked closed is low given the age of the data. "Not closed" does not mean open.
- **Duplicates.** 3,345 rows repeat a name within about 100 metres. This misses duplicates under different spellings.
- **Personal numbers.** 22,280 phone values look like mobile numbers. Review these under the privacy rules before publishing.

Real records are in the [200-row sample](../tools/foursquare/sample/china_sample.csv), with phone, website and email replaced by yes/no flags.

## Method

[`extract_china.py`](../tools/foursquare/extract_china.py) reads only the China rows (about 30 seconds, 59 MB). [`assign_regions.py`](../tools/foursquare/assign_regions.py) places each point in a province, city and district using Overture division polygons. [`coverage.py`](../tools/foursquare/coverage.py) writes the tables.

Boundaries: [Overture Maps divisions](https://docs.overturemaps.org/guides/divisions/) 2026-12-16.0, © OpenStreetMap contributors, ODbL. Places: Foursquare OS Places, © Foursquare Labs, Inc., Apache-2.0 ([NOTICE](../tools/foursquare/sample/NOTICE.txt)).
