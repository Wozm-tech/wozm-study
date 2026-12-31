# Foursquare Coverage in China

**Measured:** 2026-12-31, on real records  
**Dataset:** FSQ Open Source Places, release **2026-12-17**, the current one (Apache-2.0), read from Foursquare's Places Portal  
**Related:** [data and API assessment](foursquare-data-and-api-assessment.md) · [extraction plan](foursquare-data-extraction-plan.md)

## Summary

- Foursquare has **916,246** places with `country = 'CN'`, of which **893,393** are not marked closed.
- **245,305** are restaurants. Only **53,515 (22%)** have a phone number and **16,091 (7%)** a website.
- **1,959** are *potential* halal candidates. Only **257** have a phone number, so nearly all need field or desk verification.
- Much of the data is old. Half of all China places were last refreshed before 4 May 2019, and only 143,901 (16%) are both open and refreshed in the year before the release.
- Coverage follows where Foursquare users travelled: Shanghai, Guangdong and Beijing hold 43% of all places. Ningxia has 2,426 and Linxia prefecture 252.

## Change since February 2025

An earlier version of this report used the 2025-02-06 release, the newest one available without an account.

| | 2025-02-06 | 2026-12-17 | Change |
|---|---:|---:|---:|
| Places | 847,656 | 916,246 | +8.1% |
| Restaurants | 245,305 | 237,657 |
| With phone | 53,515 | 50,479 |
| With website | 16,091 | 15,304 |
| With street address | 111,812 | 105,527 |
| With Chinese characters in the name | 206,505 | 201,157 |
| Refreshed in the last 12 months | 38,773 | 38,208 |

Photos, opening hours, menus, ratings and descriptions are not in this dataset, so there is no China count for any of them. Counting them would take a Premium API sample.

### Last refresh

| Year of `date_refreshed` | Places |
|---|---:|
| 2009–2014 | 195,403 |
| 2015–2019 | 322,516 |
| 2020–2023 | 117,436 |
| 2024 | 54,955 |
| 2025 | 84,678 |
| 2026 | 141,258 |

## Largest categories

| Category | Places |
|---|---:|
| Travel and Transportation > Lodging > Hotel | 119,961 |
| Dining and Drinking > Restaurant > Asian Restaurant > Chinese Restaurant | 66,941 |
| Dining and Drinking > Cafe, Coffee, and Tea House > Coffee Shop | 21,152 |
| Dining and Drinking > Cafe, Coffee, and Tea House > Café | 20,247 |
| Dining and Drinking > Restaurant > Fast Food Restaurant | 15,499 |
| Dining and Drinking > Restaurant | 15,288 |
| Dining and Drinking > Restaurant > Asian Restaurant | 14,958 |
| Business and Professional Services > Office | 14,155 |
| Community and Government > Residential Building > Apartment or Condo | 13,383 |
| Dining and Drinking > Restaurant > Asian Restaurant > Japanese Restaurant | 12,491 |
| Travel and Transportation > Lodging > Hostel | 12,323 |
| Dining and Drinking > Restaurant > Asian Restaurant > Noodle Restaurant | 11,052 |
| Landmarks and Outdoors > Structure | 10,511 |
| Business and Professional Services > Factory | 10,159 |
| Dining and Drinking > Restaurant > Asian Restaurant > Hotpot Restaurant | 9,585 |
| Dining and Drinking > Restaurant > BBQ Joint | 8,913 |
| Dining and Drinking > Restaurant > Asian Restaurant > Chinese Restaurant > Cantonese Restaurant | 8,901 |
| Business and Professional Services > Financial Service > Banking and Finance > Bank | 8,517 |
| Retail > Shopping Mall | 7,835 |
| Dining and Drinking > Bakery | 7,803 |

All 1,054 categories used in China are in [by_category.csv](../tools/foursquare/coverage/by_category.csv).

## By province

Provinces, cities and districts were assigned by coordinates, not by the dataset's own text. The `region` field is empty on 38% of rows and has 4,267 different spellings: Shanghai alone appears as `Shanghai`, `上海市`, `上海`, `Shanghai Shi`, `Shang Hai Shi`, `SHA` and others.

| Province | Places | Restaurants | Hotels | Shopping | Phone | Website | Open, refreshed in 12 mo | Mosques | Halal candidates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Shanghai 上海市 | 142,753 | 46,150 | 5,270 | 15,287 | 28,831 | 13,236 | 26,736 | 10 | 237 |
| Guangdong 广东省 | 141,142 | 45,419 | 13,809 | 11,318 | 26,038 | 7,979 | 24,235 | 29 | 319 |
| Beijing 北京市 | 110,250 | 33,761 | 5,058 | 10,075 | 19,663 | 7,559 | 18,622 | 26 | 304 |
| Zhejiang 浙江省 | 70,675 | 17,507 | 8,945 | 5,268 | 15,060 | 5,049 | 9,221 | 7 | 104 |
| Jiangsu 江苏省 | 67,577 | 18,162 | 8,549 | 5,859 | 15,402 | 4,993 | 9,301 | 17 | 99 |
| Sichuan 四川省 | 38,213 | 9,668 | 7,659 | 2,664 | 9,147 | 1,972 | 5,948 | 10 | 46 |
| Fujian 福建省 | 30,132 | 7,255 | 3,624 | 2,187 | 5,609 | 1,703 | 4,068 | 6 | 48 |
| Shandong 山东省 | 29,463 | 6,414 | 6,678 | 2,432 | 7,896 | 1,906 | 3,949 | 13 | 41 |
| Liaoning 辽宁省 | 22,279 | 5,663 | 3,618 | 2,169 | 6,062 | 1,587 | 2,472 | 6 | 40 |
| Yunnan 云南省 | 21,541 | 4,670 | 4,813 | 1,430 | 4,311 | 613 | 4,332 | 28 | 81 |
| Hubei 湖北省 | 21,023 | 4,322 | 4,257 | 1,727 | 5,422 | 1,523 | 2,632 | 3 | 22 |
| Hunan 湖南省 | 19,156 | 4,264 | 4,289 | 1,347 | 4,950 | 939 | 2,812 | 4 | 10 |
| Guangxi 广西壮族自治区 | 17,927 | 3,783 | 3,318 | 1,308 | 4,106 | 797 | 2,073 | 5 | 18 |
| Shaanxi 陕西省 | 17,442 | 3,974 | 3,606 | 1,348 | 4,685 | 1,067 | 2,643 | 22 | 103 |
| Chongqing 重庆市 | 17,270 | 4,553 | 3,268 | 1,403 | 4,278 | 933 | 3,035 | 2 | 6 |
| Anhui 安徽省 | 15,047 | 2,792 | 3,489 | 1,219 | 4,126 | 786 | 1,885 | 5 | 6 |
| Henan 河南省 | 14,357 | 2,263 | 4,067 | 1,035 | 4,503 | 784 | 1,210 | 9 | 25 |
| Hebei 河北省 | 13,358 | 1,985 | 4,204 | 1,004 | 4,047 | 817 | 1,768 | 10 | 21 |
| Tianjin 天津市 | 12,701 | 3,809 | 1,043 | 1,143 | 3,347 | 1,192 | 1,307 | 12 | 53 |
| Outside the 31 provinces used | 11,476 | 3,380 | 280 | 1,541 | 1,770 | 615 | 2,563 | 3 | 3 |
| Jiangxi 江西省 | 9,868 | 1,507 | 3,218 | 541 | 2,807 | 386 | 1,140 | 1 | 6 |
| Xinjiang 新疆维吾尔自治区 | 9,844 | 1,895 | 1,731 | 719 | 1,397 | 330 | 2,116 | 40 | 66 |
| Hainan 海南省 | 9,267 | 2,308 | 1,643 | 757 | 1,785 | 442 | 1,966 | 5 | 25 |
| Heilongjiang 黑龙江省 | 8,580 | 1,715 | 2,190 | 718 | 2,584 | 509 | 1,308 | 7 | 20 |
| Shanxi 山西省 | 7,956 | 1,176 | 2,502 | 578 | 2,249 | 454 | 975 | 3 | 9 |
| Jilin 吉林省 | 7,583 | 1,822 | 1,650 | 674 | 1,787 | 488 | 936 | 1 | 7 |
| Inner Mongolia 内蒙古自治区 | 7,003 | 1,145 | 1,998 | 445 | 1,725 | 294 | 988 | 9 | 15 |
| Guizhou 贵州省 | 6,793 | 1,175 | 1,960 | 419 | 1,822 | 237 | 1,030 | 1 | 6 |
| Gansu 甘肃省 | 6,274 | 1,060 | 1,762 | 384 | 1,705 | 228 | 1,052 | 11 | 92 |
| Tibet 西藏自治区 | 3,694 | 651 | 606 | 173 | 549 | 144 | 819 | 2 | 12 |
| Qinghai 青海省 | 3,176 | 543 | 840 | 156 | 762 | 105 | 500 | 15 | 69 |
| Ningxia 宁夏回族自治区 | 2,426 | 514 | 753 | 161 | 711 | 107 | 259 | 6 | 46 |

The group outside the 31 provinces has 11,476 places. About 10,800 of them are in Macau, coded as `CN`; the rest are at sea or on a border. Hong Kong and Taiwan have their own country codes in the dataset and are not counted here.

## Priority cities

| Place | Places | Restaurants | Hotels | Shopping | Phone | Website | Open, refreshed in 12 mo | Mosques | Halal candidates |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Guangzhou 广州市 | 48,042 | 15,435 | 3,405 | 4,176 | 9,079 | 2,793 | 8,419 | 23 | 149 |
| Shenzhen 深圳市 | 45,826 | 16,147 | 2,927 | 3,932 | 7,282 | 3,107 | 8,977 | 5 | 117 |
| Yiwu 义乌市 (county-level city) | 2,448 | 638 | 256 | 213 | 383 | 121 | 313 | 0 | 21 |
| Shanghai 上海市 | 142,753 | 46,150 | 5,270 | 15,287 | 28,831 | 13,236 | 26,736 | 10 | 237 |
| Beijing 北京市 | 110,250 | 33,761 | 5,058 | 10,075 | 19,663 | 7,559 | 18,622 | 26 | 304 |
| Xi'an 西安市 | 12,510 | 3,442 | 1,801 | 1,074 | 3,135 | 891 | 2,081 | 19 | 94 |
| Urumqi 乌鲁木齐市 | 2,705 | 672 | 493 | 280 | 625 | 145 | 424 | 14 | 27 |
| Yinchuan (Ningxia) 银川市 | 1,707 | 431 | 420 | 129 | 497 | 87 | 184 | 4 | 32 |
| Wuzhong (Ningxia) 吴忠市 | 173 | 20 | 86 | 5 | 69 | 2 | 18 | 1 | 3 |
| Lanzhou 兰州市 | 2,094 | 471 | 457 | 160 | 556 | 127 | 316 | 2 | 54 |
| Xining 西宁市 | 1,456 | 317 | 428 | 100 | 470 | 68 | 194 | 14 | 38 |
| Linxia 临夏回族自治州 | 252 | 46 | 79 | 9 | 60 | 2 | 21 | 4 | 6 |
| Kashgar 喀什地区 | 893 | 202 | 154 | 74 | 92 | 25 | 304 | 11 | 5 |
| Kunming 昆明市 | 7,473 | 1,973 | 1,053 | 653 | 1,315 | 408 | 1,514 | 9 | 27 |
| Zhengzhou 郑州市 | 5,803 | 1,171 | 924 | 471 | 1,457 | 416 | 527 | 3 | 10 |

## Top 30 cities

| City | Province | Places | Restaurants | Hotels | Shopping | Phone | Website | Open, refreshed in 12 mo | Mosques | Halal candidates |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 上海市 | Shanghai | 142,753 | 46,150 | 5,270 | 15,287 | 28,831 | 13,236 | 26,736 | 10 | 237 |
| 北京市 | Beijing | 110,250 | 33,761 | 5,058 | 10,075 | 19,663 | 7,559 | 18,622 | 26 | 304 |
| 广州市 | Guangdong | 48,042 | 15,435 | 3,405 | 4,176 | 9,079 | 2,793 | 8,419 | 23 | 149 |
| 深圳市 | Guangdong | 45,826 | 16,147 | 2,927 | 3,932 | 7,282 | 3,107 | 8,977 | 5 | 117 |
| 杭州市 | Zhejiang | 30,445 | 8,745 | 2,738 | 2,338 | 6,343 | 2,589 | 4,093 | 4 | 46 |
| 成都市 | Sichuan | 25,017 | 7,623 | 3,523 | 1,995 | 5,533 | 1,597 | 4,141 | 4 | 35 |
| 苏州市 | Jiangsu | 20,743 | 6,261 | 2,100 | 1,743 | 4,259 | 1,583 | 3,243 | 4 | 21 |
| 南京市 | Jiangsu | 19,888 | 5,817 | 1,630 | 1,680 | 4,376 | 1,419 | 2,515 | 8 | 56 |
| 重庆市 | Chongqing | 17,270 | 4,553 | 3,268 | 1,403 | 4,278 | 933 | 3,035 | 2 | 6 |
| 武汉市 | Hubei | 13,519 | 3,461 | 1,456 | 1,222 | 2,857 | 1,200 | 1,828 | 2 | 19 |
| 厦门市 | Fujian | 13,348 | 3,856 | 998 | 1,093 | 2,128 | 737 | 1,997 | 3 | 37 |
| 天津市 | Tianjin | 12,701 | 3,809 | 1,043 | 1,143 | 3,347 | 1,192 | 1,307 | 12 | 53 |
| 西安市 | Shaanxi | 12,510 | 3,442 | 1,801 | 1,074 | 3,135 | 891 | 2,081 | 19 | 94 |
| 宁波市 | Zhejiang | 11,581 | 2,951 | 1,126 | 1,004 | 2,393 | 926 | 1,619 | 2 | 19 |
| 东莞市 | Guangdong | 11,505 | 3,827 | 1,662 | 832 | 2,230 | 515 | 1,147 | 0 | 12 |
| 大连市 | Liaoning | 10,118 | 3,120 | 958 | 911 | 2,025 | 648 | 1,297 | 0 | 14 |
| 长沙市 | Hunan | 10,027 | 2,891 | 1,195 | 825 | 2,148 | 643 | 1,369 | 4 | 2 |
| 青岛市 | Shandong | 9,304 | 2,689 | 1,054 | 844 | 1,872 | 647 | 1,468 | 2 | 10 |
| 昆明市 | Yunnan | 7,473 | 1,973 | 1,053 | 653 | 1,315 | 408 | 1,514 | 9 | 27 |
| 沈阳市 | Liaoning | 7,279 | 1,929 | 840 | 891 | 2,142 | 703 | 708 | 3 | 17 |
| 佛山市 | Guangdong | 6,953 | 2,147 | 843 | 547 | 1,441 | 410 | 1,165 | 1 | 11 |
| 无锡市 | Jiangsu | 6,829 | 1,842 | 911 | 595 | 1,691 | 602 | 829 | 1 | 4 |
| 福州市 | Fujian | 6,677 | 1,631 | 624 | 488 | 1,485 | 546 | 807 | 1 | 7 |
| 南宁市 | Guangxi | 6,501 | 1,652 | 539 | 637 | 1,453 | 479 | 698 | 2 | 5 |
| 珠海市 | Guangdong | 6,445 | 2,224 | 640 | 462 | 1,036 | 348 | 1,107 | 0 | 12 |
| 郑州市 | Henan | 5,803 | 1,171 | 924 | 471 | 1,457 | 416 | 527 | 3 | 10 |
| 合肥市 | Anhui | 5,686 | 1,284 | 669 | 673 | 1,428 | 454 | 641 | 1 | 3 |
| 济南市 | Shandong | 5,390 | 1,345 | 892 | 455 | 1,581 | 433 | 741 | 3 | 10 |
| 温州市 | Zhejiang | 5,195 | 1,108 | 686 | 335 | 1,162 | 366 | 492 | 0 | 4 |
| 哈尔滨市 | Heilongjiang | 5,183 | 1,324 | 910 | 437 | 1,445 | 364 | 923 | 4 | 15 |

[All cities](../tools/foursquare/coverage/by_city.csv)

## Districts in six cities (four largest each)

| City | District | Places | Restaurants | Hotels | Phone | Halal candidates |
|---|---|---:|---:|---:|---:|---:|
| 广州市 | 天河区 | 15,073 | 5,208 | 668 | 2,723 | 34 |
| 广州市 | 越秀区 | 10,020 | 3,422 | 471 | 2,057 | 62 |
| 广州市 | 海珠区 | 5,932 | 1,985 | 297 | 1,215 | 12 |
| 广州市 | 番禺区 | 4,535 | 1,372 | 513 | 777 | 4 |
| 深圳市 | 南山区 | 14,145 | 5,125 | 471 | 1,764 | 36 |
| 深圳市 | 福田区 | 10,695 | 4,191 | 420 | 1,827 | 32 |
| 深圳市 | 宝安区 | 6,110 | 1,852 | 528 | 864 | 10 |
| 深圳市 | 罗湖区 | 5,885 | 2,327 | 389 | 1,163 | 20 |
| 上海市 | 浦东新区 | 28,678 | 8,811 | 1,390 | 5,168 | 49 |
| 上海市 | 黄浦区 | 21,985 | 7,646 | 568 | 4,468 | 47 |
| 上海市 | 徐汇区 | 18,512 | 5,636 | 396 | 3,912 | 27 |
| 上海市 | 长宁区 | 14,777 | 5,437 | 280 | 2,788 | 17 |
| 北京市 | 朝阳区 | 45,930 | 15,788 | 1,225 | 7,661 | 106 |
| 北京市 | 海淀区 | 21,223 | 6,167 | 593 | 3,561 | 73 |
| 北京市 | 东城区 | 13,809 | 4,373 | 648 | 2,762 | 39 |
| 北京市 | 西城区 | 8,554 | 2,717 | 414 | 1,871 | 48 |
| 西安市 | 雁塔区 | 4,151 | 1,347 | 392 | 972 | 26 |
| 西安市 | 碑林区 | 2,598 | 774 | 288 | 654 | 18 |
| 西安市 | 莲湖区 | 1,178 | 392 | 144 | 266 | 27 |
| 西安市 | 新城区 | 1,096 | 307 | 186 | 268 | 11 |
| 乌鲁木齐市 | 天山区 | 811 | 262 | 97 | 157 | 16 |
| 乌鲁木齐市 | 新市区 | 743 | 133 | 150 | 157 | 4 |
| 乌鲁木齐市 | 沙依巴克区 | 553 | 170 | 102 | 143 | 5 |
| 乌鲁木齐市 | 水磨沟区 | 279 | 60 | 50 | 80 | 2 |

District assignment works for 94% of places. [All districts](../tools/foursquare/coverage/by_district.csv)

## Halal restaurant discoverability

> A candidate is a lead to check. Nothing here says that a restaurant is halal.

### What can be searched

| Question | Finding |
|---|---|
| Are Chinese names searchable? | Yes in the dataset: 76% of places have Chinese characters in `name`. There is one name field, so Chinese and English are mixed (`KFC 肯德基`) and there is no language tag. |
| Does the taxonomy identify Muslim restaurants? | Partly. `Halal Restaurant` (`52e81612bcbc57f1066b79ff`) has 1,084 places. |
| Do names help? | Yes. 875 candidates were found only by name, because their category is generic or something else such as `Ramen Restaurant`. |
| Do descriptions and attributes help? | No. The open dataset has neither. |
| Can it be filtered by province and city? | Yes, after the coordinate step above. |

### Keyword hits

| Keyword in name | All places | Dining or uncategorised |
|---|---:|---:|
| 清真 | 921 | 689 |
| 清真餐厅 | 63 | 54 |
| 清真饭店 | 15 | 15 |
| 穆斯林 | 99 | 82 |
| 穆斯林餐厅 | 33 | 33 |
| Halal | 212 | 209 |
| Muslim | 308 | 287 |
| Muslim Restaurant | 114 | 113 |
| 兰州拉面 | 558 | 556 |
| 兰州牛肉面 | 190 | 190 |
| Lanzhou | 282 | 213 |

Most hits for 清真 outside dining are mosques (清真寺), which is why non-dining categories are left out.

### Potential candidates

Rule: the category is `Halal Restaurant`, **or** the name contains 清真, 穆斯林, 伊斯兰, halal, muslim, moslem or حلال; **and** the place is in dining or has no category.

| Found by | Places | Phone | Website | Email | Chinese name | Address | Refreshed in 12 mo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Category only | 742 | 126 | 12 | 0 | 558 | 362 | 163 |
| Name only | 875 | 99 | 3 | 2 | 682 | 352 | 145 |
| Both | 342 | 32 | 2 | 0 | 164 | 144 | 67 |
| **Total** | **1,959** | **257** | **17** | **2** | **1,404** | **858** | **375** |

None has a description. 1,938 are not marked closed, 5 carry a quality flag, and 90 have no category.

A further **2,643** places match only by association: a Lanzhou noodle name, or the `Xinjiang Restaurant` category. They are **not** counted as candidates, because a cuisine is not evidence of halal practice. They can form a second, lower-priority list.

### WOZM classifications

| Classification | Evidence required | What Foursquare supplies |
|---|---|---|
| Potential halal candidate | Category or name match | 1,959 places |
| Owner-claimed halal | Statement by a verified owner | None |
| Community-reported | Dated report by a user | None |
| Independently reviewed | Reviewer, checklist and date | None |
| Certified | Certificate, issuer and validity | None |

### Verification workload

- Every one of the 1,959 needs checking for three things: does it still exist, is the contact right, and what is the halal evidence.
- Start with the **372** that are not marked closed and were refreshed in the last year. 55 of them have a phone number.
- **1,702 (87%)** have no phone, so they need a local map lookup or a visit first.
- 304 are in Beijing, 237 in Shanghai, 149 in Guangzhou, 117 in Shenzhen and 94 in Xi'an. Those five cities hold 46% of the list.
- The list is far from complete. It finds 32 candidates in Yinchuan and 6 in Linxia prefecture, both with large Hui Muslim communities.

## Data quality seen in the records

- **Wrong positions.** Two records named 大雁塔 (Giant Wild Goose Pagoda, Xi'an) sit about 5 km from the pagoda.
- **Coordinates may be mixed.** Foursquare's schema says WGS-84. A look at a handful of landmarks suggests that some China points use the offset GCJ-02 system of Chinese maps instead, a difference of several hundred metres. This was not a full test. Check positions against a licensed Chinese map before relying on them.
- **Few closures recorded.** 2.5% marked closed is low given the age of the data. "Not closed" does not mean open.
- **Duplicates.** 3,587 rows repeat a name within about 100 metres. This misses duplicates under different spellings.
- **Personal numbers.** 22,950 phone values look like mobile numbers. Review these under the privacy rules before publishing.

Real records are in the [200-row sample](../tools/foursquare/sample/china_sample.csv), with phone, website and email replaced by yes/no flags.

## Method

[`extract_china_portal.py`](../tools/foursquare/extract_china_portal.py) reads only the China rows (about 30 seconds, 64 MB) and needs a free portal token. [`extract_china.py`](../tools/foursquare/extract_china.py) gets the February 2025 release without one. [`assign_regions.py`](../tools/foursquare/assign_regions.py) places each point in a province, city and district using Overture division polygons. [`coverage.py`](../tools/foursquare/coverage.py) writes the tables.

Boundaries: [Overture Maps divisions](https://docs.overturemaps.org/guides/divisions/) 2026-12-16.0, © OpenStreetMap contributors, ODbL. Places: Foursquare OS Places, © Foursquare Labs, Inc., Apache-2.0 ([NOTICE](../tools/foursquare/sample/NOTICE.txt)).
