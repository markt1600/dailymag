# MACRO LEDGER

The Macro Desk's memory. Rendered by `tools/macro_ledger.py` from `state/macro-ledger.json` — do not edit by hand.
Last fetch: 2026-12-05T21:02:50Z.

## The Call

**A real-rate shock: the Federal Reserve tightening** — held since No. 162, last stated No. 184 (2026-12-06).

What would change it:
- The Federal Reserve does not raise rates on 9 December (98.2 per cent priced for a rise to 4.00-4.25, Investing.com Fed Rate Monitor 12:35am EST 5 Dec)
- The 10-year real yield closes below 2.60 per cent by 18 December (2.95 on 3 December, Treasury real yield curve)
- The high-yield credit spread closes above 4.0 points by 18 December (3.48 on 3 December, FRED BAMLH0A0HYM2), which would make it a growth scare rather than a rate shock

### Earlier calls

- No. 162 to No. 166: A real-rate shock: the Federal Reserve tightening into an energy supply shock

## Four

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| vwra | VWRA, Vanguard FTSE All-World UCITS ETF, NAV (US$) | 182.37 | 2026-12-04 | +1.27 | — | — | — | up 2 weeks running; 80% of its 1-year range | Vanguard FTSE All-World UCITS ETF (USD) Acc product page (vanguard.co.uk), read at source 5 Dec ~21:40 UTC: NAV US$182.37 at close 4 Dec (-2.32, -1.26%); London market price GBP140.82 at close 4 Dec (-1.12%); portfolio data 31 Oct (P/E 19.6x, earnings growth 19.7%) |
| pimco_income_1w | PIMCO GIS Income Fund, SGD-hedged class, 1-week total return (%) | -0.81 | 2026-12-04 | -1.57 | — | — | — | down 1 week running; 43% of its 1-year range | POEMS fund finder, PIMCO GIS Income Admin SGD Hedged (IE00B91RQ825), read at source 4 Dec ~21:15 UTC: 1w -0.8065, 1m -0.9636, 3m -2.9069, 6m -3.5641, YTD -4.2187, 1y -4.1073, 12m div yield 6.84; undated, no price |
| gold | Gold, spot (US$/oz) | 3,795 | 2026-12-04 | +141.10 | — | — | — | up 2 weeks running; 82% of its 1-year range | Kitco spot gold, final Friday 4 Dec 2026 quote shown at 21:11 UTC Sat 5 Dec (page timestamp 4:11pm NY, market closed): bid 3,794.10 / ask 3,796.10 (mid 3,795.10), +61.40 (+1.64%), range 3,630.00-3,797.20; supersedes the 4:13pm NY 4 Dec read of 3,783.60 |
| btc | Bitcoin, Coinbase (US$) | 43,878 | 2026-12-04 | -16,058 | -31,983 | -35,781 | -48,476 | down 1 week running; at its 1-year low | FRED CBBTCUSD |
| pimco_income_usd_1w | PIMCO GIS Income Fund, USD class, 1-week total return (%) | -0.67 | 2026-12-04 | -1.44 | — | — | — | down 1 week running; 45% of its 1-year range | POEMS fund finder, PIMCO GIS Inc E USD Inc (IE00B8K7V925), read at source 4 Dec ~21:15 UTC: 1w -0.6667 (unchanged from 3 Dec read), 1m -0.7807, 3m -2.3766, 6m -2.4991, YTD -2.2146, 1y -2.0180, 12m div yield 6.60; undated, no price |

## Rates

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| us2y | US 2-year Treasury yield (%) | 4.86 | 2026-12-03 | +0.25 | +0.40 | +0.52 | +1.37 | up 1 week running; 96% of its 1-year range | FRED DGS2 |
| us10y | US 10-year Treasury yield (%) | 5.08 | 2026-12-03 | +0.23 | +0.24 | +0.31 | +1.02 | up 1 week running; 83% of its 1-year range | FRED DGS10 |
| real10y | US 10-year real yield (TIPS) (%) | 2.95 | 2026-12-03 | +0.22 | +0.35 | +0.53 | +1.13 | up 1 week running; at its 1-year high | FRED DFII10 |
| breakeven10 | US 10-year breakeven inflation (%) | 2.11 | 2026-12-04 | -0.04 | -0.12 | -0.24 | -0.15 | down 1 week running; at its 1-year low | FRED T10YIE |
| curve2s10s | US 10-year minus 2-year (pp) | 0.22 | 2026-12-04 | -0.03 | -0.13 | -0.19 | -0.37 | down 2 weeks running; 5% of its 1-year range | FRED T10Y2Y |
| termprem10 | US 10-year term premium (Kim-Wright) (pp) | 0.87 | 2026-11-27 | -0.02 | -0.04 | -0.00 | +0.43 | down 2 weeks running; 65% of its 1-year range | FRED THREEFYTP10 |

## Liquidity

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fed_bs | Federal Reserve balance sheet (US$tn) | 6.74 | 2026-12-02 | +0.01 | -0.01 | +0.00 | +0.19 | up 1 week running; 90% of its 1-year range | FRED WALCL |
| rrp | Fed overnight reverse repo (US$bn) | 0.50 | 2026-12-04 | +0.15 | +0.35 | -0.17 | -1.73 | up 1 week running; at its 1-year low | FRED RRPONTSYD |
| tga | US Treasury General Account (US$bn) | 962.70 | 2026-12-02 | +60.70 | +5.50 | -5.20 | +59.30 | up 1 week running; 83% of its 1-year range | FRED WTREGEN |
| sofr | Secured Overnight Financing Rate (%) | 3.93 | 2026-12-03 | -0.02 | +0.01 | +0.27 | -0.02 | down 1 week running; 81% of its 1-year range | FRED SOFR |
| nfci | Chicago Fed financial conditions (above 0 = tight) (index) | -0.41 | 2026-11-27 | +0.01 | +0.05 | +0.14 | +0.10 | up 14 weeks running; at its 1-year high | FRED NFCI |
| dollar | Broad trade-weighted US dollar (index) | 123.99 | 2026-11-27 | +0.39 | +2.32 | +5.24 | +2.74 | up 5 weeks running; at its 1-year high | FRED DTWEXBGS |

## Credit

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| hy_oas | US high-yield credit spread (pp) | 3.48 | 2026-12-03 | -0.29 | 0.00 | +0.83 | +0.59 | down 1 week running; 75% of its 1-year range | FRED BAMLH0A0HYM2 |
| ig_oas | US investment-grade credit spread (pp) | 0.93 | 2026-12-03 | -0.06 | 0.00 | +0.12 | +0.12 | down 1 week running; 77% of its 1-year range | FRED BAMLC0A0CM |
| vix | VIX equity volatility (index) | 18.46 | 2026-12-03 | -8.34 | -9.72 | +4.14 | +2.38 | down 2 weeks running; 22% of its 1-year range | FRED VIXCLS |

## Inflation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cpi_yoy | US consumer prices, year on year (%) | 3.72 | 2026-09-01 | — | +0.37 | +0.26 | +0.70 | 75% of its 1-year range | FRED CPIAUCSL |
| core_cpi_yoy | US core consumer prices, year on year (%) | 2.57 | 2026-09-01 | — | +0.12 | 0.00 | -0.45 | 21% of its 1-year range | FRED CPILFESL |
| unemp | US unemployment rate (%) | 4.00 | 2026-11-01 | — | -0.10 | -0.10 | -0.50 | at its 1-year low | FRED UNRATE |
| claims | US initial jobless claims (thousand) | 181.00 | 2026-11-28 | -10.00 | -10.00 | -26.00 | -37.00 | down 2 weeks running; at its 1-year low | FRED ICSA |
| brent | Brent crude, spot (US$) | 98.28 | 2026-12-01 | +6.48 | -8.75 | +2.26 | +34.06 | up 1 week running; 49% of its 1-year range | FRED DCOILBRENTEU |

## Growth

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| gdpnow | Atlanta Fed GDPNow, current quarter (% saar) | 3.10 | 2026-10-01 | — | — | -0.17 | -1.13 | down 1 week running | FRED GDPNOW |
| eps_growth | S&P 500 blended earnings growth, current quarter (%) | 29.50 | 2026-12-03 | -3.40 | -0.60 | — | — | down 1 week running | FactSet Earnings Insight 4 Dec 2026, read at source: Q4 2026 estimated growth 29.5% (29.6% a week earlier, 27.6% on 30 Sep) — series now the Q4 estimate as Q3 is 99% reported (Q3 blended 32.9% on 20 Nov); CY2026 34.4%, CY2027 16.5%; net margin Q4 15.0%; 52 negative / 56 positive Q4 guidance |
| fwd_eps | S&P 500 forward 12-month earnings per share (US$) | 423.20 | 2026-12-03 | +3.60 | +7.38 | — | — | up 1 week running | FactSet Earnings Insight 4 Dec 2026, read at source: 7,405.98 close / 17.5 forward P/E = 423.2 computed by the desk; CY2026 bottom-up EPS 367.20 (361.95 on 30 Sep); CY2027 bottom-up 427.70; Q4 bottom-up 94.94 (93.52 on 30 Sep) |

## Valuation

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| fwd_pe | S&P 500 forward price/earnings (x) | 17.50 | 2026-12-03 | +0.40 | -0.20 | — | — | up 1 week running | FactSet Earnings Insight, John Butters, 4 Dec 2026 (EarningsInsight_120426.pdf), read at source ~21:12 UTC 4 Dec: forward 12-month P/E 17.5 vs 5-yr 19.7, 10-yr 19.1, 19.0 on 30 Sep; trailing 23.7; index -3.2% and forward EPS +4.8% since 30 Sep; bottom-up target 9,066.01 vs close 7,405.98 |
| cape | Shiller cyclically adjusted P/E (x) | 36.44 | 2026-11-20 | — | — | — | — | — | multpl.com Shiller PE, 4:00pm EST Fri 20 Nov close 36.44 (-1.41, -3.73%); read at source |
| vwra_us | All-world index: United States weight (%) | 62.73 | 2026-11-30 | — | -0.10 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, data as at 30 Nov 2026 (the index VWRA tracks), read at source 4 Dec ~21:13 UTC: USA 62.73%, Japan 5.89, UK 3.18, Canada 3.03, Taiwan 3.11, China 2.59; 4,197 constituents; dividend yield 1.69%; Technology industry 31.83%. Vanguard VWRA product page still shows 31 Oct portfolio data (US 62.83) on 4 Dec |
| vwra_top10 | All-world index: top-ten holdings weight (%) | 23.51 | 2026-11-30 | — | -0.03 | — | — | — | FTSE Russell factsheet, FTSE All-World Index, 30 Nov 2026, read at source: top ten 23.51% (Apple 5.08, Microsoft 3.59, Nvidia 3.53, Amazon 2.49, Alphabet A 1.71, TSMC 1.67, Broadcom 1.50, Meta 1.38, Alphabet C 1.38, Tesla 1.20); fund's 31 Oct figure 23.54 with Nvidia 4.55 |

## Flows

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| cftc_ust10 | Speculative net position, 10-year Treasury futures (thousand contracts) | -2,468 | 2026-12-01 | +99.00 | -205.70 | — | — | up 1 week running | CFTC Traders in Financial Futures, futures only (financial_lf.htm), positions 1 Dec 2026 released 4 Dec, UST 10Y NOTE leveraged funds long 600,018 / short 3,068,482 (long +56,553, short -41,899 on week); net -2,468,464 computed by the desk; read at source ~21:20 UTC 4 Dec |
| equity_flows | US equity fund and ETF flows, latest week (US$bn) | -8.63 | 2026-11-24 | -45.65 | -29.30 | — | — | down 1 week running; 88% of its 1-year range | ICI estimated long-term mutual fund and ETF combined flows, released 2 Dec 2026, week ended 24 Nov: total -20,647m; equity -8,633m (domestic -775m, world -7,858m); hybrid -4,714m; bond -4,219m (taxable -5,245m, muni +1,026m); commodity -3,080m; prior week equity revised to 56,105m; read at source 2 Dec ~21:15 UTC |
| bond_flows | US bond fund and ETF flows, latest week (US$bn) | -4.22 | 2026-11-24 | -5.89 | -4.05 | — | — | down 3 weeks running; 3% of its 1-year range | ICI combined flows, released 2 Dec 2026, week ended 24 Nov: bond -4,219m (taxable -5,245m, municipal +1,026m); second straight outflow; read at source 2 Dec ~21:15 UTC |
| cb_gold | Central-bank net gold purchases, latest month (tonnes) | 40.00 | 2026-10-31 | — | -21.00 | — | — | — | World Gold Council Gold Focus, 'Central bank gold buying marches on in October' (Marissa Salim, 3 Dec 2026), read at source 3 Dec ~21:20 UTC: net 40t in October (Sept 61t); China/PBoC +26t (YTD 129t), Poland +17t (YTD 140t, top), Uzbekistan +7t (YTD 63t); sellers Russia -9t (YTD -72t), Kazakhstan -6t, Turkey -2t (YTD -83t); YTD aggregate not stated (228t to Sept + 40t = 268t computed by the desk) |
| btc_etf_flows | US spot bitcoin ETF net flows, latest week (US$bn) | -1.80 | 2026-12-04 | -0.16 | -0.52 | — | — | down 1 week running | Farside Investors data as reported by crypto.news (Lawrence Mondal, 5 Dec 09:16 UTC), read at source 5 Dec ~21:20 UTC: Mon 30 Nov -423.5m, Tue -314.4m, Wed +190.2m, Thu -715.6m, Fri -535.7m = -1.80bn; IBIT -1.54bn (Fri -528.4m); cumulative net inflows 49.47bn; TokenPost (5 Dec) and CEO Economy (5 Dec) confirm -1.80bn; farside.co.uk not fetched from the sandbox |

## Asia

| Key | Indicator | Latest | As of | 1 week | 4 weeks | 13 weeks | 1 year | Trend | Source |
|---|---|---|---|---|---|---|---|---|---|
| usdjpy | US dollar / Japanese yen (yen) | 159.28 | 2026-11-23 | -0.37 | +1.70 | +0.11 | +2.70 | down 1 week running; 59% of its 1-year range | FRED DEXJPUS |
| usdcny | US dollar / Chinese yuan (yuan) | 6.66 | 2026-11-23 | 0.00 | -0.01 | -0.06 | -0.44 | up 1 week running; 4% of its 1-year range | FRED DEXCHUS |
| jgb10 | Japan 10-year government bond yield (%) | 2.78 | 2026-12-02 | +0.07 | -0.03 | -0.15 | +0.97 | up 1 week running; 73% of its 1-year range | Japan Ministry of Finance jgbcme.csv (Interest Rate December 2026), 10-year 2.783 on 2 Dec 2026 (2.724 on 1 Dec, 2.710 on 30 Nov); 2-year 1.851, 30-year 3.996; 3 Dec not yet posted; read at source 3 Dec ~21:12 UTC |
| china_tsf | China total social financing, year on year (%) | 7.20 | 2026-10-31 | — | +0.10 | — | — | — | People's Bank of China October 2026 financial statistics, released 13 Nov, re-confirmed 26 Nov via Guangming Daily (gmw.cn) 13 Nov: stock 469.16tn yuan +7.2% y/y; government bonds 106.41tn +14.4%; RMB loans to real economy 279.31tn +4.6%; M2 +7.1%, M1 +4.4%; October flow 1.15tn; November data due mid-December; PBoC English site not updated since 2025 |

