# MACRO LEDGER

The Macro Desk's memory. Rendered by `tools/macro_ledger.py` from `state/macro-ledger.json` — do not edit by hand.
Last fetch: 2026-12-21T21:02:31Z.

## The Call

**A real-rate shock: the Federal Reserve tightening** — held since No. 162, last stated No. 200 (2026-12-22).

What would change it:
- Overnight funding rate (SOFR) prints above 4.25% (top of the Fed's 4-4.25 band) by 15 Jan 2027 (4.18 on 18 Dec)
- US 10-year real yield closes below 2.60% by 15 Jan 2027 (2.87 on 21 Dec, Treasury real curve)
- Junk-bond spread closes above 4.00 points by 31 Dec 2026 (3.65 on 18 Dec)

### Earlier calls

- No. 162 to No. 166: A real-rate shock: the Federal Reserve tightening into an energy supply shock

## Four

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| vwra | VWRA, Vanguard FTSE All-World UCITS ETF, NAV (US$) | 180.39 | 2026-12-18 | +3.82 | +7.42 | — | — | up 1 week running; 63% of its 1-year range | Vanguard FTSE All-World UCITS ETF (USD) Acc product page (vanguard.co.uk/professional/product/etf/equity/9679/ftse-all-world-ucits-etf-usd-accumulating), fetched with curl and re-read at source 21 Dec 21:05 UTC: navPrices latest still asOfDate 2026-12-18 price 180.387 (+1.20%); 21 Dec NAV not yet posted; London USD line market price 21 Dec 181.68 (+0.82, +0.45%); portfolio 30 Nov: 3,571 stocks, P/E 18.9x, earnings growth 18.9%, US 62.86%, top ten 23.38% (desk sum) |
| pimco_income_1w | PIMCO GIS Income Fund, SGD-hedged class, 1-week total return (%) | -0.11 | 2026-12-21 | -0.80 | -0.69 | — | — | down 1 week running; 63% of its 1-year range | POEMS fund finder, PIMCO GIS Income Admin SGD Hedged (IE00B91RQ825), read at source 21 Dec 21:05 UTC (undated, no price): 1w -0.1149, 1m +0.8800, 3m -0.2331, 6m -3.0885, YTD -3.3288, 1y -3.2163; 12m div yield 6.84%; Nov payout 0.046157 |
| gold | Gold, spot (US$/oz) | 3,618 | 2026-12-21 | -42.20 | -17.40 | — | — | down 2 weeks running; 25% of its 1-year range | Kitco spot gold (kitco.com/charts/gold), read at source 21 Dec 21:07 UTC, page stamp Dec 21 2026 16:06 NY: bid 3,618.10 / ask 3,620.10, -38.80 (-1.06%) on day, range 3,611.20-3,689.30; silver 41.935 -1.96% |
| btc | Bitcoin, Coinbase (US$) | 45,783 | 2026-12-20 | +80.20 | -15,209 | -35,471 | -42,540 | up 1 week running; 5% of its 1-year range | FRED CBBTCUSD |
| pimco_income_usd_1w | PIMCO GIS Income Fund, USD class, 1-week total return (%) | -0.11 | 2026-12-21 | -0.89 | -0.67 | — | — | down 1 week running; 59% of its 1-year range | POEMS fund finder, PIMCO GIS Inc E USD Inc (IE00B8K7V925), read at source 21 Dec 21:05 UTC (undated, no price): 1w -0.1106, 1m +1.1110, 3m +0.3305, 6m -2.0348, YTD -1.2302, 1y -1.1333; 12m div yield 6.60%; Nov payout 0.0496 |

## Rates

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| us2y | US 2-year Treasury yield (%) | 4.81 | 2026-12-17 | +0.03 | +0.05 | +0.14 | +1.32 | up 1 week running; 93% of its 1-year range | FRED DGS2 |
| us10y | US 10-year Treasury yield (%) | 4.99 | 2026-12-17 | +0.06 | -0.05 | +0.05 | +0.83 | up 1 week running; 76% of its 1-year range | FRED DGS10 |
| real10y | US 10-year real yield (TIPS) (%) | 2.86 | 2026-12-17 | +0.06 | -0.02 | +0.25 | +0.94 | up 1 week running; 93% of its 1-year range | FRED DFII10 |
| breakeven10 | US 10-year breakeven inflation (%) | 2.14 | 2026-12-18 | +0.05 | -0.01 | -0.19 | -0.10 | up 1 week running; 16% of its 1-year range | FRED T10YIE |
| curve2s10s | US 10-year minus 2-year (pp) | 0.17 | 2026-12-18 | +0.03 | -0.12 | -0.08 | -0.49 | up 1 week running; 5% of its 1-year range | FRED T10Y2Y |
| termprem10 | US 10-year term premium (Kim-Wright) (pp) | 0.85 | 2026-12-11 | -0.06 | -0.14 | -0.11 | +0.29 | down 1 week running; 61% of its 1-year range | FRED THREEFYTP10 |

## Liquidity

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fed_bs | Federal Reserve balance sheet (US$tn) | 6.75 | 2026-12-16 | +0.01 | +0.01 | +0.00 | +0.21 | up 3 weeks running; 95% of its 1-year range | FRED WALCL |
| rrp | Fed overnight reverse repo (US$bn) | 0.30 | 2026-12-21 | -0.03 | -0.05 | -0.29 | -2.75 | down 2 weeks running; at its 1-year low | FRED RRPONTSYD |
| tga | US Treasury General Account (US$bn) | 849.70 | 2026-12-16 | -17.80 | -66.90 | -27.30 | -9.20 | down 2 weeks running; 39% of its 1-year range | FRED WTREGEN |
| sofr | Secured Overnight Financing Rate (%) | 4.18 | 2026-12-18 | +0.05 | +0.26 | +0.33 | +0.52 | up 2 weeks running; 97% of its 1-year range | FRED SOFR |
| nfci | Chicago Fed financial conditions (above 0 = tight) (index) | -0.43 | 2026-12-11 | -0.00 | 0.00 | +0.10 | +0.08 | down 2 weeks running; 95% of its 1-year range | FRED NFCI |
| dollar | Broad trade-weighted US dollar (index) | 125.16 | 2026-12-11 | +0.57 | +2.51 | +6.95 | +5.18 | up 7 weeks running; at its 1-year high | FRED DTWEXBGS |

## Credit

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| hy_oas | US high-yield credit spread (pp) | 3.65 | 2026-12-18 | -0.15 | -0.11 | +0.97 | +0.70 | down 1 week running; 80% of its 1-year range | FRED BAMLH0A0HYM2 |
| ig_oas | US investment-grade credit spread (pp) | 0.97 | 2026-12-18 | -0.02 | -0.01 | +0.20 | +0.16 | down 1 week running; 80% of its 1-year range | FRED BAMLC0A0CM |
| vix | VIX equity volatility (index) | 17.39 | 2026-12-18 | -5.86 | -18.50 | +2.58 | +0.52 | down 1 week running; 17% of its 1-year range | FRED VIXCLS |

## Inflation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cpi_yoy | US consumer prices, year on year (%) | 3.73 | 2026-11-01 | — | — | +0.38 | +1.03 | 75% of its 1-year range | FRED CPIAUCSL |
| core_cpi_yoy | US core consumer prices, year on year (%) | 2.93 | 2026-11-01 | — | — | +0.48 | +0.33 | at its 1-year high | FRED CPILFESL |
| unemp | US unemployment rate (%) | 4.00 | 2026-11-01 | — | -0.10 | -0.10 | -0.50 | at its 1-year low | FRED UNRATE |
| claims | US initial jobless claims (thousand) | 181.00 | 2026-12-12 | -14.00 | -21.00 | -17.00 | -54.00 | down 1 week running; at its 1-year low | FRED ICSA |
| brent | Brent crude, spot (US$) | 83.33 | 2026-12-15 | -18.03 | -9.61 | -47.47 | +21.78 | down 1 week running; 30% of its 1-year range | FRED DCOILBRENTEU |

## Growth

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| gdpnow | Atlanta Fed GDPNow, current quarter (% saar) | 1.47 | 2026-10-01 | — | — | -1.81 | -2.77 | down 1 week running | FRED GDPNOW |
| eps_growth | S&P 500 blended earnings growth, current quarter (%) | 29.10 | 2026-12-17 | -0.30 | -2.80 | — | — | down 3 weeks running; at its 1-year low | FactSet Earnings Insight 18 Dec 2026 (EarningsInsight_121826.pdf, John Butters, https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_121826.pdf), read at source 18 Dec ~21:15 UTC: Q4 2026 est growth 29.1% (29.3 prior week, 27.6 at 30 Sep); Q4 bottom-up EPS +1.1% since 30 Sep (93.52->94.56; 94.89 on 10 Dec); Q4 revenue growth 14.6%; guidance 59 positive / 54 negative (52%, 5-yr avg 40%); CY2026 +34.3%, CY2027 +16.4% (ex-NVIDIA & Micron 9.5%; Mag 7 14.0% vs other 493 17.3%); CY27 net margin 16.4% record; next report 8 Jan |
| fwd_eps | S&P 500 forward 12-month earnings per share (US$) | 425.83 | 2026-12-17 | +1.33 | +6.23 | — | — | up 3 weeks running | FactSet Earnings Insight 18 Dec 2026 (https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_121826.pdf), read at source 18 Dec ~21:15 UTC: closing price 7,196.60 / forward P/E 16.9 = 425.83 computed by the desk (P/E rounded to 0.1, so +/-1.3); FactSet: forward 12m EPS +5.4% since 30 Sep |

## Valuation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fwd_pe | S&P 500 forward price/earnings (x) | 16.90 | 2026-12-17 | +0.30 | -0.20 | — | — | up 1 week running; 6% of its 1-year range | FactSet Earnings Insight 18 Dec 2026 (https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_121826.pdf), read at source 18 Dec ~21:15 UTC: forward 12m P/E 16.9 vs 5-yr 19.7, 10-yr 19.1, 19.0 at 30 Sep; price -5.9% since 30 Sep while fwd EPS +5.4%; trailing P/E 22.6 (5-yr 24.4, 10-yr 23.7); bottom-up target 9,006.76 (+25.2% vs close 7,196.60); Buy ratings 59.6% |
| cape | Shiller cyclically adjusted P/E (x) | 38.33 | 2026-12-03 | +1.89 | — | — | — | — | Robert Shiller's own data file ie_data.xls (shillerdata.com, downloaded and read at source 11 Dec ~21:30 UTC): Dec 2026 CAPE 38.33 on the 3 Dec close 7,405.98 (Nov 38.37, Oct 40.27, Aug 41.09 2026 high; Dec 2016 27.87; Dec 1999 peak 44.20; median since 1881 16.6); Excess CAPE Yield 0.96% Dec (0.75 Oct, lowest since Mar 2002; 2.91 Dec 2016; median since 1881 3.29); multpl.com refused (503/tunnel closed) this run |
| vwra_us | All-world index: United States weight (%) | 62.73 | 2026-11-30 | — | -0.10 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, data as at 30 Nov 2026 (the index VWRA tracks), read at source 4 Dec ~21:13 UTC: USA 62.73%, Japan 5.89, UK 3.18, Canada 3.03, Taiwan 3.11, China 2.59; 4,197 constituents; dividend yield 1.69%; Technology industry 31.83%. Vanguard VWRA product page still shows 31 Oct portfolio data (US 62.83) on 4 Dec |
| vwra_top10 | All-world index: top-ten holdings weight (%) | 23.51 | 2026-11-30 | — | -0.03 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, 30 Nov 2026, read at source: top ten 23.51% (Apple 5.08, Microsoft 3.59, Nvidia 3.53, Amazon 2.49, Alphabet A 1.71, TSMC 1.67, Broadcom 1.50, Meta 1.38, Alphabet C 1.38, Tesla 1.20); fund's 31 Oct figure 23.54 with Nvidia 4.55 |

## Flows

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cftc_ust10 | Speculative net position, 10-year Treasury futures (thousand contracts) | -2,539 | 2026-12-16 | +77.80 | -57.20 | — | — | up 1 week running | CFTC Traders in Financial Futures, futures only (cftc.gov/dea/futures/financial_lf.htm), header 'Positions as of December 16, 2026', 'Changes from: December 14, 2026' (non-standard dates as printed; prior ledger reading 8 Dec), UST 10Y NOTE leveraged funds long 662,902 / short 3,202,124 (long +13,709, short -30,136 vs 14 Dec); net -2,539,222 computed by the desk (vs -2,617,385 on 8 Dec); open interest 6,315,217; read at source 18 Dec ~21:15 UTC |
| equity_flows | US equity fund and ETF flows, latest week (US$bn) | -3.03 | 2026-12-09 | -12.63 | -40.05 | — | — | down 1 week running; 89% of its 1-year range | ICI combined estimated flows (ici.org/research/stats/combined_flows), released 16 Dec, week ended 9 Dec, read at source 16 Dec ~21:25 UTC: equity -3,033m (domestic +1,792m, world -4,825m), hybrid -4,106m, commodity +627m, total -11,153m; prior week revised equity +9,644m |
| bond_flows | US bond fund and ETF flows, latest week (US$bn) | -4.64 | 2026-12-09 | +5.59 | -6.31 | — | — | up 1 week running; 16% of its 1-year range | ICI combined flows, released 16 Dec, week ended 9 Dec, read at source 16 Dec ~21:25 UTC: bond -4,641m (taxable -2,723m, muni -1,918m); prior week revised -10,233m |
| cb_gold | Central-bank net gold purchases, latest month (tonnes) | 40.00 | 2026-10-31 | — | -21.00 | +17.00 | — | 77% of its 1-year range | World Gold Council Gold Focus, 'Central bank gold buying marches on in October' (Marissa Salim, 3 Dec 2026), read at source 3 Dec ~21:20 UTC: net 40t in October (Sept 61t); China/PBoC +26t (YTD 129t), Poland +17t (YTD 140t, top), Uzbekistan +7t (YTD 63t); sellers Russia -9t (YTD -72t), Kazakhstan -6t, Turkey -2t (YTD -83t); YTD aggregate not stated (228t to Sept + 40t = 268t computed by the desk) |
| btc_etf_flows | US spot bitcoin ETF net flows, latest week (US$bn) | -0.90 | 2026-12-18 | -1.47 | +0.89 | — | — | down 1 week running; 38% of its 1-year range | Farside Investors data as reported by FinanceFeeds (Karthik Subramanian, 'Crypto ETFs Attract $59.5 Million on Friday as Ethereum Ends 11-Week Outflow Streak', 21 Dec 2026), read at source 21 Dec ~21:15 UTC: Fri 18 Dec bitcoin ETFs +12.6m (IBIT +18.6m, FBTC +3.0m, BRRR +2.3m, HODL +1.9m, BTCW -13.2m), ending six outflow sessions (-1.153bn); full week 14-18 Dec -902.4m (BlackRock -433.2m, Fidelity -394.7m); prior week +571.3m; Mon 21 Dec not yet in a named report; farside.co.uk 403 from sandbox. Resolves H695 (Friday) |

## Asia

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| usdjpy | US dollar / Japanese yen (yen) | 161.33 | 2026-12-11 | +0.78 | +1.40 | +7.62 | +6.18 | up 3 weeks running; 77% of its 1-year range | FRED DEXJPUS |
| usdcny | US dollar / Chinese yuan (yuan) | 6.68 | 2026-12-11 | +0.01 | +0.01 | -0.03 | -0.38 | up 2 weeks running; 8% of its 1-year range | FRED DEXCHUS |
| jgb10 | Japan 10-year government bond yield (%) | 2.73 | 2026-12-18 | +0.04 | -0.10 | -0.25 | +0.78 | up 1 week running; 66% of its 1-year range | Japan Ministry of Finance jgbcme.csv (mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv), read at source 21 Dec ~21:15 UTC: 10-year 2.733 on 18 Dec, BoJ hike day (2.701 on 17 Dec); 2-year 1.870, 5-year 2.158, 30-year 3.953, 40-year 4.004; 21 Dec not yet posted |
| china_tsf | China total social financing, year on year (%) | 7.00 | 2026-11-30 | — | -0.20 | — | — | — | People's Bank of China, 2026年11月金融统计数据报告 (pbc.gov.cn 调查统计司, posted 14 Dec 17:00 Beijing), read at source 14 Dec ~21:20 UTC: TSF stock 470.67tn yuan +7.0% y/y (Oct 7.2); RMB loans to real economy 279.39tn +4.5%; govt bonds 107.71tn +14.3%; Jan-Nov TSF flow 30.21tn, 3.18tn less than a year earlier; RMB loans Jan-Nov +11.64tn (households -1.80tn); M2 +7.1%, M1 +4.2% |

