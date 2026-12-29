# MACRO LEDGER

The Macro Desk's memory. Rendered by `tools/macro_ledger.py` from `state/macro-ledger.json` — do not edit by hand.
Last fetch: 2026-12-29T21:03:38Z.

## The Call

**A real-rate shock: the Federal Reserve tightening** — held since No. 162, last stated No. 208 (2026-12-30).

What would change it:
- US 10-year real yield closes below 2.60% by 15 Jan 2027 (2.89 on 29 Dec, Treasury real curve)
- Junk-bond spread closes above 4.00 points by 31 Dec 2026 (3.52 on 28 Dec)
- Core PCE prices, year on year, fall below 3.2% in December's figures (BEA, 28 Jan 2027; 3.4 in November)
- US 10-year breakeven inflation closes above 2.50% by 31 Mar 2027, an inflation scare rather than a real-rate shock (2.17 on 28 Dec)

### Earlier calls

- No. 162 to No. 166: A real-rate shock: the Federal Reserve tightening into an energy supply shock

## Four

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| vwra | VWRA, Vanguard FTSE All-World UCITS ETF, NAV (US$) | 183.20 | 2026-12-28 | +1.27 | +0.48 | — | — | up 2 weeks running; 87% of its 1-year range | Vanguard FTSE All-World UCITS ETF (USD) Acc product page (vanguard.co.uk/professional/product/etf/equity/9679), curl, read at source 29 Dec ~21:09 UTC: NAV US$183.2007 at closure 28 Dec (-US$0.43, -0.23%; 24 Dec US$183.6314); market value GBP 143.76 at 29 Dec; 52-week high 195.62, low 161.35; portfolio 30 Nov unchanged (US 62.86, Japan 5.92; P/E 18.9x) |
| pimco_income_1w | PIMCO GIS Income Fund, SGD-hedged class, 1-week total return (%) | 0.12 | 2026-12-25 | +0.23 | -0.65 | — | — | up 1 week running; 70% of its 1-year range | POEMS fund finder, PIMCO GIS Income Admin SGD Hedged (IE00B91RQ825), curl, re-read at source 29 Dec ~21:10 UTC, unchanged since 25 Dec (undated, no price; Morningstar data): 1w +0.1153, 1m +0.3007, 3m +1.2539, 6m -3.4086, YTD -3.44, 1y -3.4285, 3y ann. 2.2633; 12m dividend yield 6.84% |
| gold | Gold, spot (US$/oz) | 3,539 | 2026-12-29 | -58.40 | -71.40 | — | — | down 3 weeks running; at its 1-year low | Kitco live gold (kitco.com/charts/gold), curl, read at source 29 Dec ~21:10 UTC, page stamp Dec 29 2026 4:08 p.m. ET: bid 3,539.30, -53.60 (-1.49%) from previous close; day range 3,536.70-3,625.00 |
| btc | Bitcoin, Coinbase (US$) | 48,806 | 2026-12-28 | +829.80 | -10,534 | -34,681 | -39,223 | up 2 weeks running; 11% of its 1-year range | FRED CBBTCUSD |
| pimco_income_usd_1w | PIMCO GIS Income Fund, USD class, 1-week total return (%) | 0.11 | 2026-12-25 | +0.11 | -0.66 | — | — | up 1 week running; 66% of its 1-year range | POEMS fund finder, PIMCO GIS Inc E USD Inc (IE00B8K7V925), curl, re-read at source 29 Dec ~21:10 UTC, unchanged since 25 Dec (undated, no price; Morningstar data): 1w +0.1110, 1m +0.4398, 3m +1.6638, 6m -2.3485, YTD -1.3396, 1y -1.3442, 3y ann. 4.1616; 12m dividend yield 6.60% |

## Rates

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| us2y | US 2-year Treasury yield (%) | 4.85 | 2026-12-24 | +0.04 | +0.24 | -0.02 | +1.38 | up 2 weeks running; 95% of its 1-year range | FRED DGS2 |
| us10y | US 10-year Treasury yield (%) | 5.04 | 2026-12-24 | +0.05 | +0.19 | -0.14 | +0.89 | up 2 weeks running; 80% of its 1-year range | FRED DGS10 |
| real10y | US 10-year real yield (TIPS) (%) | 2.87 | 2026-12-24 | +0.01 | +0.14 | +0.02 | +0.96 | up 2 weeks running; 93% of its 1-year range | FRED DFII10 |
| breakeven10 | US 10-year breakeven inflation (%) | 2.17 | 2026-12-28 | +0.02 | +0.02 | -0.17 | -0.06 | up 2 weeks running; 23% of its 1-year range | FRED T10YIE |
| curve2s10s | US 10-year minus 2-year (pp) | 0.19 | 2026-12-28 | +0.03 | 0.00 | -0.13 | -0.49 | up 2 weeks running; 8% of its 1-year range | FRED T10Y2Y |
| termprem10 | US 10-year term premium (Kim-Wright) (pp) | 0.90 | 2026-12-24 | +0.03 | +0.06 | -0.13 | +0.33 | up 2 weeks running; 68% of its 1-year range | FRED THREEFYTP10 |

## Liquidity

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fed_bs | Federal Reserve balance sheet (US$tn) | 6.76 | 2026-12-23 | +0.01 | +0.03 | +0.01 | +0.20 | up 4 weeks running; at its 1-year high | FRED WALCL |
| rrp | Fed overnight reverse repo (US$bn) | 0.72 | 2026-12-29 | +0.46 | +0.15 | -10.72 | -9.83 | up 1 week running; at its 1-year low | FRED RRPONTSYD |
| tga | US Treasury General Account (US$bn) | 900.40 | 2026-12-23 | +50.70 | -1.60 | -76.70 | +67.30 | up 1 week running; 59% of its 1-year range | FRED WTREGEN |
| sofr | Secured Overnight Financing Rate (%) | 4.22 | 2026-12-28 | +0.05 | +0.19 | +0.32 | +0.46 | up 3 weeks running; at its 1-year high | FRED SOFR |
| nfci | Chicago Fed financial conditions (above 0 = tight) (index) | -0.44 | 2026-12-18 | -0.01 | -0.01 | +0.08 | +0.08 | down 3 weeks running; 92% of its 1-year range | FRED NFCI |
| dollar | Broad trade-weighted US dollar (index) | 125.37 | 2026-12-24 | -0.41 | +1.27 | +4.82 | +5.94 | down 1 week running; 91% of its 1-year range | FRED DTWEXBGS |

## Credit

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| hy_oas | US high-yield credit spread (pp) | 3.52 | 2026-12-28 | -0.05 | -0.08 | +0.50 | +0.66 | down 2 weeks running; 70% of its 1-year range | FRED BAMLH0A0HYM2 |
| ig_oas | US investment-grade credit spread (pp) | 0.96 | 2026-12-28 | 0.00 | 0.00 | +0.13 | +0.17 | 77% of its 1-year range | FRED BAMLC0A0CM |
| vix | VIX equity volatility (index) | 15.43 | 2026-12-28 | -1.57 | -6.42 | -0.64 | +1.83 | down 2 weeks running; 6% of its 1-year range | FRED VIXCLS |

## Inflation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cpi_yoy | US consumer prices, year on year (%) | 3.73 | 2026-11-01 | — | — | +0.38 | +1.03 | 75% of its 1-year range | FRED CPIAUCSL |
| core_cpi_yoy | US core consumer prices, year on year (%) | 2.93 | 2026-11-01 | — | — | +0.48 | +0.33 | at its 1-year high | FRED CPILFESL |
| unemp | US unemployment rate (%) | 4.00 | 2026-11-01 | — | -0.10 | -0.10 | -0.50 | at its 1-year low | FRED UNRATE |
| claims | US initial jobless claims (thousand) | 181.00 | 2026-12-19 | 0.00 | -10.00 | -17.00 | -43.00 | at its 1-year low | FRED ICSA |
| brent | Brent crude, spot (US$) | 93.05 | 2026-12-22 | +9.72 | +1.25 | -21.84 | +30.83 | up 1 week running; 41% of its 1-year range | FRED DCOILBRENTEU |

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
| cftc_ust10 | Speculative net position, 10-year Treasury futures (thousand contracts) | -2,607 | 2026-12-21 | +9.80 | -125.20 | — | — | up 1 week running; 3% of its 1-year range | CFTC Traders in Financial Futures, futures only (cftc.gov/dea/futures/financial_lf.htm), header 'Positions as of December 21, 2026', 'Changes from: December 16, 2026' (non-standard dates as printed), read past character 90,000: UST 10Y NOTE (CFTC 043602) leveraged funds long 648,404 / short 3,255,636 (long -14,498, short +53,512); net -2,607,232 computed by the desk (vs -2,539,222 on 16 Dec, -68,010); asset managers long 4,020,863 / short 778,089; open interest 6,300,708 (-14,509); read at source 23 Dec ~21:10 UTC |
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

