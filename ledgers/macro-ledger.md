# MACRO LEDGER

The Macro Desk's memory. Rendered by `tools/macro_ledger.py` from `state/macro-ledger.json` — do not edit by hand.
Last fetch: 2026-12-15T21:02:54Z.

## The Call

**A real-rate shock: the Federal Reserve tightening** — held since No. 162, last stated No. 193 (2026-12-15).

What would change it:
- The 10-year real yield closes below 2.60 per cent by 18 December (2.78 on 14 December, US Treasury)
- The US high-yield credit spread closes above 4.00 points by 31 December (3.80 on 11 December, FRED)
- SOFR prints 4.35 per cent or higher, or standing-repo take-up tops US$74.6bn, on any day through 5 January 2027 (4.13 on 11 December, New York Fed)
- FactSet's fourth-quarter bottom-up S&P 500 earnings estimate falls below US$93.52, its 30 September level, by 15 January 2027 (US$94.89 on 10 December)

### Earlier calls

- No. 162 to No. 166: A real-rate shock: the Federal Reserve tightening into an energy supply shock

## Four

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| vwra | VWRA, Vanguard FTSE All-World UCITS ETF, NAV (US$) | 176.57 | 2026-12-11 | -5.80 | — | — | — | down 1 week running; 31% of its 1-year range | Vanguard FTSE All-World UCITS ETF (USD) Acc product page (vanguard.co.uk), re-read at source 14 Dec ~21:15 UTC: NAV US$176.57 at close 11 Dec (-0.81, -0.46%) still the latest; 14 Dec NAV not yet posted; portfolio data 31 Oct (US 62.83, Japan 5.94, P/E 19.6x, 3,574 stocks) |
| pimco_income_1w | PIMCO GIS Income Fund, SGD-hedged class, 1-week total return (%) | 0.69 | 2026-12-14 | +1.27 | — | — | — | up 1 week running; 96% of its 1-year range | POEMS fund finder, PIMCO GIS Income Admin SGD Hedged (IE00B91RQ825), read at source 14 Dec ~21:12 UTC: 1w +0.6944, 1m +0.3012, 3m -0.4557, 6m -2.7669, YTD -3.2175, 1y -2.9022, 12m div yield 6.84; undated, no price; figures changed since 12 Dec read (NAV updated) |
| gold | Gold, spot (US$/oz) | 3,660 | 2026-12-14 | -119.60 | — | — | — | down 1 week running; 39% of its 1-year range | Kitco spot gold, read at source 14 Dec (page stamp 4:05pm EST): bid 3,659.30 / ask 3,661.30, -70.50 (-1.89%), range 3,653.70-3,748.60 |
| btc | Bitcoin, Coinbase (US$) | 45,515 | 2026-12-14 | -1,769 | -19,023 | -32,685 | -42,945 | down 8 weeks running; 5% of its 1-year range | FRED CBBTCUSD |
| pimco_income_usd_1w | PIMCO GIS Income Fund, USD class, 1-week total return (%) | 0.78 | 2026-12-14 | +1.22 | — | — | — | up 1 week running; at its 1-year high | POEMS fund finder, PIMCO GIS Inc E USD Inc (IE00B8K7V925), read at source 14 Dec ~21:12 UTC: 1w +0.7804, 1m +0.4400, 3m +0.0044, 6m -1.7199, YTD -1.1208, 1y -0.7177, 12m div yield 6.60; undated, no price; YTD moved from -1.4490 (12 Dec read), so the NAV has updated (resolves H531) |

## Rates

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| us2y | US 2-year Treasury yield (%) | 4.74 | 2026-12-11 | -0.05 | -0.14 | +0.11 | +1.22 | down 1 week running; 88% of its 1-year range | FRED DGS2 |
| us10y | US 10-year Treasury yield (%) | 4.88 | 2026-12-11 | -0.13 | -0.27 | -0.08 | +0.74 | down 1 week running; 68% of its 1-year range | FRED DGS10 |
| real10y | US 10-year real yield (TIPS) (%) | 2.79 | 2026-12-11 | -0.11 | -0.12 | +0.19 | +0.90 | down 1 week running; 87% of its 1-year range | FRED DFII10 |
| breakeven10 | US 10-year breakeven inflation (%) | 2.08 | 2026-12-14 | -0.04 | -0.12 | -0.29 | -0.18 | down 2 weeks running; at its 1-year low | FRED T10YIE |
| curve2s10s | US 10-year minus 2-year (pp) | 0.14 | 2026-12-14 | -0.08 | -0.15 | -0.18 | -0.53 | down 1 week running; at its 1-year low | FRED T10Y2Y |
| termprem10 | US 10-year term premium (Kim-Wright) (pp) | 0.85 | 2026-12-11 | -0.06 | -0.14 | -0.11 | +0.29 | down 1 week running; 61% of its 1-year range | FRED THREEFYTP10 |

## Liquidity

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fed_bs | Federal Reserve balance sheet (US$tn) | 6.74 | 2026-12-09 | +0.01 | -0.02 | +0.00 | +0.21 | up 2 weeks running; 92% of its 1-year range | FRED WALCL |
| rrp | Fed overnight reverse repo (US$bn) | 0.33 | 2026-12-15 | -0.15 | -0.02 | -0.37 | -2.27 | down 2 weeks running; at its 1-year low | FRED RRPONTSYD |
| tga | US Treasury General Account (US$bn) | 867.50 | 2026-12-09 | -95.20 | -46.90 | -15.80 | -69.70 | down 1 week running; 46% of its 1-year range | FRED WTREGEN |
| sofr | Secured Overnight Financing Rate (%) | 4.14 | 2026-12-14 | +0.23 | +0.21 | +0.52 | +0.47 | up 1 week running; at its 1-year high | FRED SOFR |
| nfci | Chicago Fed financial conditions (above 0 = tight) (index) | -0.42 | 2026-12-04 | +0.00 | +0.02 | +0.12 | +0.09 | up 15 weeks running; at its 1-year high | FRED NFCI |
| dollar | Broad trade-weighted US dollar (index) | 125.16 | 2026-12-11 | +0.57 | +2.51 | +6.95 | +5.18 | up 7 weeks running; at its 1-year high | FRED DTWEXBGS |

## Credit

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| hy_oas | US high-yield credit spread (pp) | 3.85 | 2026-12-14 | +0.22 | +0.51 | +1.14 | +0.94 | up 2 weeks running; at its 1-year high | FRED BAMLH0A0HYM2 |
| ig_oas | US investment-grade credit spread (pp) | 1.01 | 2026-12-14 | +0.05 | +0.11 | +0.21 | +0.21 | up 1 week running; at its 1-year high | FRED BAMLC0A0CM |
| vix | VIX equity volatility (index) | 24.61 | 2026-12-14 | +1.35 | +1.70 | +7.51 | +8.87 | up 2 weeks running; 50% of its 1-year range | FRED VIXCLS |

## Inflation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cpi_yoy | US consumer prices, year on year (%) | 3.73 | 2026-11-01 | — | — | +0.38 | +1.03 | 75% of its 1-year range | FRED CPIAUCSL |
| core_cpi_yoy | US core consumer prices, year on year (%) | 2.93 | 2026-11-01 | — | — | +0.48 | +0.33 | at its 1-year high | FRED CPILFESL |
| unemp | US unemployment rate (%) | 4.00 | 2026-11-01 | — | -0.10 | -0.10 | -0.50 | at its 1-year low | FRED UNRATE |
| claims | US initial jobless claims (thousand) | 193.00 | 2026-12-05 | +12.00 | -9.00 | -14.00 | -23.00 | up 1 week running; 22% of its 1-year range | FRED ICSA |
| brent | Brent crude, spot (US$) | 101.36 | 2026-12-08 | +3.08 | +11.20 | -4.76 | +38.06 | up 2 weeks running; 53% of its 1-year range | FRED DCOILBRENTEU |

## Growth

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| gdpnow | Atlanta Fed GDPNow, current quarter (% saar) | 1.51 | 2026-10-01 | — | — | -1.76 | -2.73 | down 1 week running | FRED GDPNOW |
| eps_growth | S&P 500 blended earnings growth, current quarter (%) | 29.40 | 2026-12-10 | -0.10 | -2.00 | — | — | down 2 weeks running | FactSet Earnings Insight 11 Dec 2026 (EarningsInsight_121126.pdf, John Butters), re-read at source 14 Dec ~21:10 UTC (latest weekly; next 18 Dec): Q4 2026 est growth 29.4% (27.6 at 30 Sep); Q4 bottom-up EPS +1.5% since 30 Sep (93.52->94.89) vs 5-yr avg -2.3%, 10-yr -2.4%; Q4 guidance 57 positive / 53 negative (52%, 5-yr avg 40%); CY2026 +34.4%, Mag 7 +54.8% vs other 493 +27.7%; CY2027 +16.3%; Q2 2027 +4.0%; CY26 margin 15.5% record |
| fwd_eps | S&P 500 forward 12-month earnings per share (US$) | 424.50 | 2026-12-10 | +1.30 | +8.68 | — | — | up 2 weeks running | FactSet Earnings Insight 11 Dec 2026, re-read at source 14 Dec ~21:10 UTC: 7,046.57/16.6 computed by the desk; forward 12m EPS +5.1% since 30 Sep while price -7.9% |

## Valuation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fwd_pe | S&P 500 forward price/earnings (x) | 16.60 | 2026-12-10 | -0.90 | -1.10 | — | — | down 1 week running | FactSet Earnings Insight 11 Dec 2026, re-read at source 14 Dec ~21:10 UTC: forward P/E 16.6 vs 5-yr 19.7, 10-yr 19.1, 19.0 at 30 Sep; trailing 22.6; bottom-up target 9,045.40 (+28.4%); 31 Dec 2025 target 8,016.78 overshot by 13.8% |
| cape | Shiller cyclically adjusted P/E (x) | 38.33 | 2026-12-03 | +1.89 | — | — | — | — | Robert Shiller's own data file ie_data.xls (shillerdata.com, downloaded and read at source 11 Dec ~21:30 UTC): Dec 2026 CAPE 38.33 on the 3 Dec close 7,405.98 (Nov 38.37, Oct 40.27, Aug 41.09 2026 high; Dec 2016 27.87; Dec 1999 peak 44.20; median since 1881 16.6); Excess CAPE Yield 0.96% Dec (0.75 Oct, lowest since Mar 2002; 2.91 Dec 2016; median since 1881 3.29); multpl.com refused (503/tunnel closed) this run |
| vwra_us | All-world index: United States weight (%) | 62.73 | 2026-11-30 | — | -0.10 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, data as at 30 Nov 2026 (the index VWRA tracks), read at source 4 Dec ~21:13 UTC: USA 62.73%, Japan 5.89, UK 3.18, Canada 3.03, Taiwan 3.11, China 2.59; 4,197 constituents; dividend yield 1.69%; Technology industry 31.83%. Vanguard VWRA product page still shows 31 Oct portfolio data (US 62.83) on 4 Dec |
| vwra_top10 | All-world index: top-ten holdings weight (%) | 23.51 | 2026-11-30 | — | -0.03 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, 30 Nov 2026, read at source: top ten 23.51% (Apple 5.08, Microsoft 3.59, Nvidia 3.53, Amazon 2.49, Alphabet A 1.71, TSMC 1.67, Broadcom 1.50, Meta 1.38, Alphabet C 1.38, Tesla 1.20); fund's 31 Oct figure 23.54 with Nvidia 4.55 |

## Flows

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cftc_ust10 | Speculative net position, 10-year Treasury futures (thousand contracts) | -2,617 | 2026-12-08 | -149.00 | -315.70 | — | — | down 1 week running | CFTC Traders in Financial Futures, futures only (financial_lf.htm), positions 8 Dec 2026 released 11 Dec, UST 10Y NOTE leveraged funds long 589,601 / short 3,206,986 (long -10,417, short +138,504 on week); net -2,617,385 computed by the desk; open interest 6,314,309; read at source ~21:45 UTC 11 Dec |
| equity_flows | US equity fund and ETF flows, latest week (US$bn) | 9.60 | 2026-12-02 | +18.24 | -7.83 | — | — | up 1 week running; 91% of its 1-year range | ICI combined estimated flows (ici.org/research/stats/combined_flows), released 9 Dec, week ended 2 Dec, read at source 9 Dec ~21:10 UTC: equity +9,604m (domestic +7,001m, world +2,604m), hybrid -3,465m, total -4,015m; prior week revised equity -8,498m |
| bond_flows | US bond fund and ETF flows, latest week (US$bn) | -10.23 | 2026-12-02 | -6.01 | -12.59 | — | — | down 1 week running; at its 1-year low | ICI combined flows, released 9 Dec, week ended 2 Dec, read at source 9 Dec ~21:10 UTC: bond -10,230m (taxable -7,233m, muni -2,996m); prior week revised -4,223m |
| cb_gold | Central-bank net gold purchases, latest month (tonnes) | 40.00 | 2026-10-31 | — | -21.00 | +17.00 | — | 77% of its 1-year range | World Gold Council Gold Focus, 'Central bank gold buying marches on in October' (Marissa Salim, 3 Dec 2026), read at source 3 Dec ~21:20 UTC: net 40t in October (Sept 61t); China/PBoC +26t (YTD 129t), Poland +17t (YTD 140t, top), Uzbekistan +7t (YTD 63t); sellers Russia -9t (YTD -72t), Kazakhstan -6t, Turkey -2t (YTD -83t); YTD aggregate not stated (228t to Sept + 40t = 268t computed by the desk) |
| btc_etf_flows | US spot bitcoin ETF net flows, latest week (US$bn) | 0.57 | 2026-12-11 | +2.37 | +1.64 | — | — | up 1 week running | Farside Investors data as reported by Analytics Insight (Yusuf Islam, 12 Dec 2026), read at source 12 Dec: week ended 11 Dec +571.3m (Mon +214m, Tue +418.2m, Wed +177.1m, Thu+Fri -238m combined); FBTC +606.1m, IBIT +42.2m, GBTC -46.5m, MSBT -47.9m; December first nine sessions -804.2m; daily Mon-Wed confirmed by The Block (SoSoValue, 9 Dec) and Crypto Briefing (10 Dec); farside.co.uk not fetched from the sandbox |

## Asia

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| usdjpy | US dollar / Japanese yen (yen) | 161.33 | 2026-12-11 | +0.78 | +1.40 | +7.62 | +6.18 | up 3 weeks running; 77% of its 1-year range | FRED DEXJPUS |
| usdcny | US dollar / Chinese yuan (yuan) | 6.68 | 2026-12-11 | +0.01 | +0.01 | -0.03 | -0.38 | up 2 weeks running; 8% of its 1-year range | FRED DEXCHUS |
| jgb10 | Japan 10-year government bond yield (%) | 2.69 | 2026-12-09 | -0.09 | -0.00 | -0.22 | +0.74 | down 1 week running; 65% of its 1-year range | Japan Ministry of Finance jgbcme.csv, read at source 10 Dec ~21:15 UTC: 10-year 2.694 on 9 Dec (2.720 on 8 Dec, 2.771 on 7 Dec, 3.097 peak 2 Oct); 2-year 1.822, 30-year 3.951, 40-year 4.006 |
| china_tsf | China total social financing, year on year (%) | 7.00 | 2026-11-30 | — | -0.20 | — | — | — | People's Bank of China, 2026年11月金融统计数据报告 (pbc.gov.cn 调查统计司, posted 14 Dec 17:00 Beijing), read at source 14 Dec ~21:20 UTC: TSF stock 470.67tn yuan +7.0% y/y (Oct 7.2); RMB loans to real economy 279.39tn +4.5%; govt bonds 107.71tn +14.3%; Jan-Nov TSF flow 30.21tn, 3.18tn less than a year earlier; RMB loans Jan-Nov +11.64tn (households -1.80tn); M2 +7.1%, M1 +4.2% |

