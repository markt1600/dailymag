# MACRO LEDGER

The Macro Desk's memory. Rendered by `tools/macro_ledger.py` from `state/macro-ledger.json` — do not edit by hand.
Last fetch: 2026-12-30T21:03:27Z.

## The Call

**A real-rate shock: the Federal Reserve tightening** — held since No. 162, last stated No. 209 (2026-12-31).

What would change it:
- US 10-year real yield closes below 2.60% by 15 Jan 2027 (2.90 on 30 Dec, Treasury real curve)
- Core PCE prices, year on year, fall below 3.2% in December's figures (BEA, 28 Jan 2027; 3.4 in November)
- US 10-year breakeven inflation closes above 2.50% by 31 Mar 2027, an inflation scare rather than a real-rate shock (2.18 on 29 Dec)
- Junk-bond spread closes above 4.00 points by 31 Mar 2027, a credit squeeze taking over from rates (3.51 on 29 Dec; replaces the 31 Dec 2026 test, which lapsed unmet)

### Earlier calls

- No. 162 to No. 166: A real-rate shock: the Federal Reserve tightening into an energy supply shock

## Four

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| vwra | VWRA, Vanguard FTSE All-World UCITS ETF, NAV (US$) | 183.17 | 2026-12-29 | +1.88 | -0.81 | — | — | up 2 weeks running; 86% of its 1-year range | Vanguard FTSE All-World UCITS ETF (USD) Acc product page (vanguard.co.uk/professional/product/etf/equity/9679), curl, read at source 30 Dec ~21:10 UTC: NAV US$183.1728 at closure 29 Dec (-US$0.0279, -0.02%; 28 Dec US$183.2007); market price EUR 172.06, GBP 143.46 on 30 Dec; NAV 52-week high 195.6216 (13 Aug), low 161.3506 (30 Mar) |
| pimco_income_1w | PIMCO GIS Income Fund, SGD-hedged class, 1-week total return (%) | -0.23 | 2026-12-30 | +0.46 | +0.05 | — | — | up 1 week running; 59% of its 1-year range | POEMS fund finder, PIMCO GIS Income Admin SGD Hedged (IE00B91RQ825), curl, read at source 30 Dec ~21:08 UTC, changed since 29 Dec (undated, no price; Morningstar data): 1w -0.2307, 1m -0.4603, 3m +1.2975, 6m -3.9618, YTD -3.7738, 1y -3.8625, 3y ann. 2.1412; 12m dividend yield 6.84%; last distribution S$0.046157 ex 25 Nov |
| gold | Gold, spot (US$/oz) | 3,522 | 2026-12-30 | -100.10 | -138.30 | — | — | down 3 weeks running; at its 1-year low | Kitco live gold (kitco.com/charts/gold), curl, read at source 30 Dec ~21:10 UTC, page stamp Dec 30 2026 4:08 p.m. ET: bid 3,521.90, -20.30 (-0.57%) from previous close (3,542.20); day range 3,513.00-3,573.70 |
| btc | Bitcoin, Coinbase (US$) | 47,982 | 2026-12-29 | +979.29 | -11,755 | -35,655 | -39,073 | up 2 weeks running; 9% of its 1-year range | FRED CBBTCUSD |
| pimco_income_usd_1w | PIMCO GIS Income Fund, USD class, 1-week total return (%) | -0.11 | 2026-12-30 | +0.55 | +0.23 | — | — | up 1 week running; 59% of its 1-year range | POEMS fund finder, PIMCO GIS Inc E USD Inc (IE00B8K7V925), curl, read at source 30 Dec ~21:08 UTC, changed since 29 Dec (undated, no price; Morningstar data): 1w -0.1110, 1m -0.1110 (as printed, identical), 3m +1.8947, 6m -2.8664, YTD -1.5583, 1y -1.6639, 3y ann. 4.0500; 12m dividend yield 6.60%; last distribution US$0.0496 ex 25 Nov |

## Rates

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| us2y | US 2-year Treasury yield (%) | 4.85 | 2026-12-28 | -0.01 | +0.11 | -0.07 | +1.39 | down 1 week running; 95% of its 1-year range | FRED DGS2 |
| us10y | US 10-year Treasury yield (%) | 5.04 | 2026-12-28 | +0.02 | +0.11 | -0.20 | +0.90 | up 2 weeks running; 80% of its 1-year range | FRED DGS10 |
| real10y | US 10-year real yield (TIPS) (%) | 2.87 | 2026-12-28 | 0.00 | +0.09 | -0.03 | +0.96 | 93% of its 1-year range | FRED DFII10 |
| breakeven10 | US 10-year breakeven inflation (%) | 2.18 | 2026-12-29 | +0.02 | 0.00 | -0.17 | -0.04 | up 2 weeks running; 26% of its 1-year range | FRED T10YIE |
| curve2s10s | US 10-year minus 2-year (pp) | 0.22 | 2026-12-29 | +0.05 | 0.00 | -0.15 | -0.45 | up 1 week running; 13% of its 1-year range | FRED T10Y2Y |
| termprem10 | US 10-year term premium (Kim-Wright) (pp) | 0.90 | 2026-12-24 | +0.03 | +0.06 | -0.13 | +0.33 | up 2 weeks running; 68% of its 1-year range | FRED THREEFYTP10 |

## Liquidity

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fed_bs | Federal Reserve balance sheet (US$tn) | 6.76 | 2026-12-23 | +0.01 | +0.03 | +0.01 | +0.20 | up 4 weeks running; at its 1-year high | FRED WALCL |
| rrp | Fed overnight reverse repo (US$bn) | 0.60 | 2026-12-30 | -0.81 | -0.28 | -10.94 | -12.01 | down 2 weeks running; at its 1-year low | FRED RRPONTSYD |
| tga | US Treasury General Account (US$bn) | 900.40 | 2026-12-23 | +50.70 | -1.60 | -76.70 | +67.30 | up 1 week running; 59% of its 1-year range | FRED WTREGEN |
| sofr | Secured Overnight Financing Rate (%) | 4.21 | 2026-12-29 | +0.04 | +0.19 | +0.33 | +0.44 | up 1 week running; at its 1-year high | FRED SOFR |
| nfci | Chicago Fed financial conditions (above 0 = tight) (index) | -0.46 | 2026-12-25 | -0.01 | -0.03 | +0.05 | +0.07 | down 4 weeks running; 76% of its 1-year range | FRED NFCI |
| dollar | Broad trade-weighted US dollar (index) | 125.37 | 2026-12-24 | -0.41 | +1.27 | +4.82 | +5.94 | down 1 week running; 91% of its 1-year range | FRED DTWEXBGS |

## Credit

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| hy_oas | US high-yield credit spread (pp) | 3.51 | 2026-12-29 | -0.07 | 0.00 | +0.43 | +0.64 | down 2 weeks running; 69% of its 1-year range | FRED BAMLH0A0HYM2 |
| ig_oas | US investment-grade credit spread (pp) | 0.96 | 2026-12-29 | -0.01 | +0.01 | +0.12 | +0.17 | down 2 weeks running; 77% of its 1-year range | FRED BAMLC0A0CM |
| vix | VIX equity volatility (index) | 15.55 | 2026-12-29 | -1.80 | -3.53 | -0.49 | +1.35 | down 2 weeks running; 6% of its 1-year range | FRED VIXCLS |

## Inflation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cpi_yoy | US consumer prices, year on year (%) | 3.73 | 2026-11-01 | — | — | +0.38 | +1.03 | 75% of its 1-year range | FRED CPIAUCSL |
| core_cpi_yoy | US core consumer prices, year on year (%) | 2.93 | 2026-11-01 | — | — | +0.48 | +0.33 | at its 1-year high | FRED CPILFESL |
| unemp | US unemployment rate (%) | 4.00 | 2026-11-01 | — | -0.10 | -0.10 | -0.50 | at its 1-year low | FRED UNRATE |
| claims | US initial jobless claims (thousand) | 181.00 | 2026-12-19 | 0.00 | -10.00 | -17.00 | -43.00 | at its 1-year low | FRED ICSA |
| brent | Brent crude, spot (US$) | 88.09 | 2026-12-29 | -4.96 | -10.19 | -25.87 | +24.99 | down 1 week running; 35% of its 1-year range | FRED DCOILBRENTEU |

## Growth

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| gdpnow | Atlanta Fed GDPNow, current quarter (% saar) | 0.78 | 2026-10-01 | — | — | -2.50 | -3.46 | down 1 week running | FRED GDPNOW |
| eps_growth | S&P 500 blended earnings growth, current quarter (%) | 29.10 | 2026-12-17 | -0.30 | -2.80 | — | — | down 3 weeks running; at its 1-year low | FactSet Earnings Insight 18 Dec 2026 (EarningsInsight_121826.pdf, John Butters) remains the newest: re-read at source 28 Dec ~21:12 UTC; PDFs for 23, 24 and 28 Dec return 404; report p1: 'next edition of the report will be published on January 8' (none 25 Dec or 1 Jan); FactSet Insight RSS read 28 Dec: newest Butters post 21 Dec (Buy ratings 59.6%). Q4 2026 est growth 29.1% (27.6 at 30 Sep); IT sector est earnings +4.8% since 30 Sep (296.1bn->310.4bn) while IT price -15.9%; Micron Q4 EPS est to 39.93 from 35.52 and NVIDIA to 2.86 from 2.73 the largest IT contributors; CY2027 +16.4%, ex-NVIDIA and Micron 9.5%; Mag 7 14.0 vs other 493 17.3; CY27 revenue +9.9%, net margin 16.4% (record since 2008) |
| fwd_eps | S&P 500 forward 12-month earnings per share (US$) | 425.83 | 2026-12-17 | +1.33 | +6.23 | — | — | up 3 weeks running | FactSet Earnings Insight 18 Dec 2026, re-read at source 28 Dec ~21:12 UTC (newest; next 8 Jan): 7,196.60 / 16.9 computed by the desk; forward 12m EPS +5.4% since 30 Sep |

## Valuation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fwd_pe | S&P 500 forward price/earnings (x) | 16.90 | 2026-12-17 | +0.30 | -0.20 | — | — | up 1 week running; 6% of its 1-year range | FactSet Earnings Insight 18 Dec 2026 (John Butters), re-read at source 28 Dec ~21:12 UTC, still the newest (next 8 Jan): forward 12m P/E 16.9 vs 5-yr 19.7, 10-yr 19.1 (22.0 at end-2025, 19.0 at 30 Sep) |
| cape | Shiller cyclically adjusted P/E (x) | 38.33 | 2026-12-03 | +1.89 | — | — | — | — | Robert Shiller's ie_data.xls (shillerdata.com link to img1.wsimg.com, file last saved 4 Dec 2026), downloaded and re-read at source 25 Dec ~21:12 UTC; no newer file since 4 Dec: Dec 2026 CAPE 38.33 on 3 Dec price 7,405.98 (Nov 38.37, Oct 40.27, Aug 41.09 2026 high); Dec values: 2006 27.28, 2008 15.38, 2016 27.87, 2021 38.30, 2022 28.32, 2024 37.71, 2025 39.59; peak 44.20 Dec 1999; CAPE at or above 38.33 only in Dec 1998-Nov 2000, Nov 2021 and since Sep 2025; median since 1881 16.62; Excess CAPE Yield Dec 0.96% (Oct 0.75, lowest since Mar 2002; Dec 2008 6.60; Dec 2016 2.91; median 3.29); multpl.com 503 this run |
| vwra_us | All-world index: United States weight (%) | 62.73 | 2026-11-30 | — | -0.10 | — | — | — | FTSE Russell factsheet, FTSE All-World Index (AWORLDS), data as at 30 Nov 2026, re-downloaded and read at source 28 Dec ~21:10 UTC (no December data yet): USA 62.73% (482 stocks), Japan 5.89, Taiwan 3.11; 4,197 constituents; dividend yield 1.69%. Vanguard VWRA page 30 Nov (re-read 28 Dec): fund US 62.86 |
| vwra_top10 | All-world index: top-ten holdings weight (%) | 23.51 | 2026-11-30 | — | -0.03 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, 30 Nov 2026, re-read at source 28 Dec ~21:10 UTC (no December data): top ten 23.51% (Apple 5.08, Microsoft 3.59, Nvidia 3.53, Amazon 2.49, Alphabet A 1.71, TSMC 1.67, Broadcom 1.50, Meta 1.38, Alphabet C 1.38, Tesla 1.20); Vanguard fund's own top ten at 30 Nov 23.38 (desk's sum, re-read 28 Dec) |

## Flows

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cftc_ust10 | Speculative net position, 10-year Treasury futures (thousand contracts) | -2,697 | 2026-12-28 | -89.73 | -129.94 | — | — | down 1 week running; at its 1-year low | CFTC Traders in Financial Futures, futures only (cftc.gov/dea/futures/financial_lf.htm), curl, read at source 30 Dec ~21:09 UTC past character 90,000: header 'Positions as of December 28, 2026', 'Changes from: December 21, 2026' (non-standard dates as printed): UST 10Y NOTE (043602) open interest 6,284,659; leveraged funds long 608,178 / short 3,305,113 (long -40,226, short +49,477); net -2,696,935 computed by the desk (vs -2,607,232 on 21 Dec, -89,703); asset managers long 4,022,120 / short 765,362; dealers long 166,887 / short 734,446 |
| equity_flows | US equity fund and ETF flows, latest week (US$bn) | -3.03 | 2026-12-09 | -12.63 | -40.05 | — | — | down 1 week running; 89% of its 1-year range | ICI combined estimated flows (ici.org/research/stats/combined_flows), released 16 Dec, week ended 9 Dec, read at source 16 Dec ~21:25 UTC: equity -3,033m (domestic +1,792m, world -4,825m), hybrid -4,106m, commodity +627m, total -11,153m; prior week revised equity +9,644m |
| bond_flows | US bond fund and ETF flows, latest week (US$bn) | -4.64 | 2026-12-09 | +5.59 | -6.31 | — | — | up 1 week running; 16% of its 1-year range | ICI combined flows, released 16 Dec, week ended 9 Dec, read at source 16 Dec ~21:25 UTC: bond -4,641m (taxable -2,723m, muni -1,918m); prior week revised -10,233m |
| cb_gold | Central-bank net gold purchases, latest month (tonnes) | 40.00 | 2026-10-31 | — | -21.00 | +17.00 | — | 77% of its 1-year range | World Gold Council Gold Focus, 'Central bank gold buying marches on in October' (Marissa Salim, 3 Dec 2026), re-read at source 26 Dec ~21:15 UTC; Gold Focus listing (gold.org/goldhub/gold-focus?category=713) read 26 Dec shows no November edition yet. October 40t (seventh straight month of buying); China +26t (YTD 129t, ~2,435t held), Poland +17t (YTD 140t; NBP reported to have reached its 700t target in early November, per Mining.com footnote), Uzbekistan +7t; Russia -9t (YTD -72t), Turkey -2t (YTD -83t). Annual: Q3 2026 321t, YTD Q3 675t (+6% y/y, GDT Q3 3 Nov); 2025 863.3t, 2024 1,092.4t (GDT FY2025, 29 Jan 2026); 2023 1,037.4t, 2022 1,081.9t (GDT FY2023); 2010-21 average 473t |
| btc_etf_flows | US spot bitcoin ETF net flows, latest week (US$bn) | 0.01 | 2026-12-24 | +0.92 | +1.80 | — | — | up 2 weeks running; 76% of its 1-year range | Farside Investors data as reported by Cryptopolitan (Ashish Kumar, 'Bitcoin ETFs finish holiday week in the green after $282M inflow', 26 Dec 2026), read at source 26 Dec ~21:10 UTC: Mon 21 Dec -216.6m, Tue 22 -77.3m, Wed 23 +19.8m, Thu 24 +281.7m (FBTC +140.8m, IBIT +135.7m, BITB +5.2m; biggest day since 8 Dec +418.2m); four-day week +7.6m (IBIT +100.7m, FBTC +41.1m, BITB -35.5m, GBTC -39.2m); prior week -902.4m; December to date about -1.7bn, November -6.2bn (SoSoValue); market shut 25 Dec. farside.co.uk 403 to sandbox. Resolves H804, H833 |

## Asia

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| usdjpy | US dollar / Japanese yen (yen) | 161.83 | 2026-12-24 | +0.19 | +3.12 | +2.91 | +6.00 | up 4 weeks running; 82% of its 1-year range | FRED DEXJPUS |
| usdcny | US dollar / Chinese yuan (yuan) | 6.68 | 2026-12-24 | -0.03 | +0.00 | -0.03 | -0.34 | down 1 week running; 8% of its 1-year range | FRED DEXCHUS |
| jgb10 | Japan 10-year government bond yield (%) | 2.77 | 2026-12-25 | +0.03 | +0.06 | -0.31 | +0.74 | up 2 weeks running; 69% of its 1-year range | Japan Ministry of Finance jgbcme.csv, read at source 28 Dec ~21:12 UTC: 10-year 2.765 on 25 Dec (2.774 on 24 Dec; 2.614 on 16 Dec); 2-year 1.892; 30-year 4.032. 28 Dec not yet posted |
| china_tsf | China total social financing, year on year (%) | 7.00 | 2026-11-30 | — | -0.20 | — | — | — | People's Bank of China, 2026年11月金融统计数据报告 (pbc.gov.cn/diaochatongjisi/116219/116225/2026121417022052141), re-read at source 24 Dec ~21:20 UTC: TSF stock +7.0% y/y (Oct 7.2, Sep 7.1, Jun 7.4, Mar 7.9, Dec 2025 8.3, Oct-Nov 2025 8.5); RMB loans +4.5% (Dec 2025 6.3); M2 +7.1%. December data due ~mid-January |

