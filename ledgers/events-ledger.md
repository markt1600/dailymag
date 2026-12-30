# The Events Ledger

Machine-readable memory for The Diary. Extracted to `state/events-ledger.json`
by `tools/extract_state.py` and gated by `tools/validate.py`.

**Why this file exists (editor, 31 Aug 2026 — reader-reported).** A Post Malone
Singapore date ran as a marquee pick in No. 84. No. 85 printed a correction
saying it had been postponed. It kept reappearing anyway, because each build
researches The Diary from scratch and the correction lived only as prose in an
Issue Log note — nothing a later session reads before it picks events. A
cancellation has to be a *fact in a table*, not a sentence in a footnote.

## Dead Events

Events that have been cancelled, postponed without a new date, or moved out of
the listing window. **A row here is a hard bar: `validate.py` fails the build if
the event name appears in any `.evt` row.** If an event is genuinely reinstated
with a confirmed new date, change its Status to `REINSTATED` (the gate ignores
those) and record the source that confirmed it — never delete the row, because
the history is the point.

| Event | Where | Was listed | Status | Checked | Source / note |
|---|---|---|---|---|---|
| リアルワールド (Real World) | Japan (Tokyo Metropolitan Theatre Playhouse, 19, 22 and 26 Jan 2027) | Not listed by MERIDIAN; surfaced while researching No. 209 | CANCELLED | 30 Dec 2026 (No. 209) | Welcome Youth 2027 performance-invitation list (rekibun.or.jp/crossing/youth/), read at source: marked &ldquo;公演中止&rdquo;, cancelled &ldquo;for various reasons&rdquo;. |
| Nozawa Onsen Ski Resort Opening Festival | Japan (Nozawa Onsen, Nagano, 19 Dec 2026) | Not listed by MERIDIAN; surfaced while researching No. 204 | POSTPONED | 25 Dec 2026 (No. 204) | nozawakanko.jp ski-suspension notice, updated 15 Dec 2026, read at source: opening festival postponed with no new date after the slopes closed on 6 Dec for want of snow. |
| Aditya Gadhvi Live in Concert | Singapore (The Star Theatre, 19 Nov 2026) | Not listed by MERIDIAN; surfaced while researching No. 170 | CANCELLED | 21 Nov 2026 | The Star Theatre&rsquo;s own events list (thestar.sg) marks the 19 November show cancelled, read 21 Nov. |
| <i>Moulin Rouge! The Musical</i>, Singapore run | Singapore | Not listed by MERIDIAN; surfaced while researching No. 152 | REINSTATED | 3 Dec 2026 (No. 182): moulinrougemusical.com/world-tour lists &ldquo;Singapore MARINA BAY SANDS 16 February &ndash; 28 March 2027 NOW ON SALE&rdquo;; BASE Entertainment Asia (baseasia.com/moulin-rouge) presents it at Sands Theatre with a live SISTIC page. Earlier note: 2 Nov 2026 | The rights-holder&rsquo;s own world-tour page lists the West End, Hamburg, Sydney and Milan and <b>not Singapore</b>. Marina Bay Sands, its theatre agency and one of the two big ticketing sites all refused this desk, so there is no second reading. Christmas Wonderland&rsquo;s 2026 dates and the Sapporo Snow Festival&rsquo;s 2027 dates were also withheld the same day &mdash; both organisers&rsquo; pages still render empty template placeholders or last year&rsquo;s dates. |
| Dee Dee Bridgewater Duo with Helen Sung | Singapore (Esplanade Recital Studio) | Not listed by MERIDIAN; surfaced while researching No. 139 | CANCELLED | 21 Oct 2026 | SISTIC&rsquo;s own live catalogue now titles the 29 October 2026 event &ldquo;[CANCELLED] Esplanade Presents | Mosaic Music Series Dee Dee Bridgewater Duo with Helen Sung&rdquo; (was S$88). Barred from any future .evt row. |
| Post Malone | Singapore | No. 84, as a 25 Sep marquee pick | CANCELLED | 31 Aug 2026 | Reader-reported cancelled. No. 85 printed a correction calling it POSTPONED; the reader reports the show is off entirely. Do not list again unless a promoter or venue announcement confirms a new date — and if it is confirmed, set Status to REINSTATED with that source. |

## Verification Log

Optional running note of the still-on checks (see THE STILL-ON CHECK in the
spec). Not gated — this is for the editor's eye, so a later session can see
when an event was last confirmed rather than re-litigating it.

| Date | Events re-checked | Outcome |
|---|---|---|
| 31 Aug 2026 | Post Malone (SG) | Pulled to Dead Events on the reader's report. |
| 6 Sep 2026 | The Weeknd (2–3 Oct); F1 SG GP + Padang (9–11 Oct); BIGBANG (17–18 Oct); Guns N' Roses (25 Nov); MCR (10–11 Nov); Babymonster (28–29 Nov); Deepavali light-up (19 Sep–22 Nov); Kyushu Basho (8–22 Nov, on-sale 19 Sep); Orsay @ Tokyo Met (14 Nov–28 Mar) | All still on against live ticketer/venue/official listings (Ticketmaster SG, thekallang.com.sg, RacingNews365, VisitSingapore, tobikan.jp, Ticket Oosumo). Post Malone NOT listed (remains CANCELLED). |
| 7 Sep 2026 | Bruno Mars (gen sale 11 Sep, shows Apr 2027); Maroon 5 (12 Feb 2027); YOASOBI (20 Feb 2027); MCR (10–11 Nov); Babymonster (28–29 Nov); teamLab Mifuneyama (to 3 Nov) — plus the standing set re-checked | All still on against official/primary ticketing (Ticketmaster SG, livenation.sg, Honeycombers, Japan Cheapo). Babymonster venue not independently confirmed (listed "verify venue"). Post Malone NOT listed (remains CANCELLED). |
| 11 Sep 2026 | Bruno Mars (presale 11 Sep / gen sale 14 Sep, shows Apr 2027); F1 SG GP + Padang (9&ndash;11 Oct, first Sprint; Killers/Lana/Janet Jackson/JJ Lin); The Weeknd (2&ndash;3 Oct); BIGBANG (17&ndash;18 Oct, 18 added); MCR (10&ndash;11 Nov, sold out); Babymonster (28&ndash;29 Nov); Snow City (final day 30 Sep); Kyushu Basho (on-sale 19 Sep, 8&ndash;22 Nov); Orsay @ Tokyo Met (14 Nov&ndash;28 Mar, advance 28 Sep); Rikugien illumination (25 Nov&ndash;6 Dec); Deepavali light-up (19 Sep&ndash;22 Nov) | All still on against official/primary ticketing (Live Nation SG, singaporegp.sg, Ticketmaster SG, thekallang, Ticket Oosumo, tobikan.jp, VisitSingapore, MissLobang). Post Malone NOT listed (remains CANCELLED); teamLab Mifuneyama not resurrected. |
| 13 Sep 2026 | F1 SG GP + first Sprint (9&ndash;11 Oct; Killers 10 Oct, Lana Del Rey debut 11 Oct); Bruno Mars (gen sale Mon 14 Sep, shows 13&ndash;18 Apr 2027); Westlife 25 Tour (16&ndash;17 Jan 2027, 16 sold out / 17 added S$138&ndash;328); BIGBANG (17&ndash;18 Oct); MCR (10&ndash;11 Nov, sold out); Guns N' Roses (25 Nov); Deepavali light-up (19 Sep&ndash;22 Nov); Art SG + SAW (22&ndash;24 / 21&ndash;31 Jan 2027); Sapporo Snow Festival (4&ndash;11 Feb 2027); Kyushu Basho (8&ndash;22 Nov, on-sale 19 Sep); Orsay @ Tokyo Met (14 Nov, advance 28 Sep); Rikugien illumination (25 Nov&ndash;6 Dec); Marunouchi Winter Illuminations (mid-Nov&ndash;mid-Feb) | All still on against official/primary ticketing (SingaporeGP, Live Nation SG, The Kallang/Ticketmaster SG, artsg.com/artweek.sg, sapporo.travel, Ticket Oosumo, tobikan.jp, japantravel). Post Malone NOT listed (remains CANCELLED). Stray Kids Dec 2026 is KAOHSIUNG not Singapore &mdash; not listed. Christmas Wonderland 2026 dates not yet official &mdash; held. |
| 8 Sep 2026 | Bruno Mars (pre-sale 11 Sep, gen sale 14 Sep, shows 13&ndash;18 Apr 2027); The Weeknd (2&ndash;3 Oct, guest Creepy Nuts); F1 SG GP + Padang (9&ndash;11 Oct); BIGBANG (17&ndash;18 Oct); MCR (10&ndash;11 Nov, sold out); Guns N' Roses (25 Nov); Babymonster (Indoor Stadium confirmed, 28&ndash;29 Nov); Maroon 5 (12 Feb 2027); YOASOBI (20 Feb 2027); Deepavali light-up (to 22 Nov); Kyushu Basho (on-sale 19 Sep, 8&ndash;22 Nov); Orsay @ Tokyo Met (14 Nov); teamLab Mifuneyama | All still on against official/primary ticketing (Live Nation SG, singaporegp.sg, Ticketmaster SG, thekallang.com.sg, Ticket Oosumo, tobikan.jp). teamLab Mifuneyama 2026 NOT confirmed on teamlab.art (2025 run ended) &mdash; DROPPED, not listed. Post Malone remains CANCELLED (not listed). |
| 14 Sep 2026 | Bruno Mars (gen sale Mon 14 Sep 10am, shows 13&ndash;18 Apr 2027); F1 SG GP + first Sprint (9&ndash;11 Oct; Killers 10 Oct, Lana Del Rey 11 Oct); The Weeknd (2&ndash;3 Oct, guest Creepy Nuts); BIGBANG (17&ndash;18 Oct); MCR (10&ndash;11 Nov, sold out); Guns N&rsquo; Roses (25 Nov); Babymonster (28&ndash;29 Nov); Westlife (16&ndash;17 Jan 2027); Art SG (22&ndash;24 Jan 2027); Deepavali light-up (19 Sep&ndash;22 Nov); Snow City (final day 30 Sep); Kyushu Basho (on-sale 19 Sep, 8&ndash;22 Nov); Orsay @ Tokyo Met (from 14 Nov); Sapporo Snow Festival (4&ndash;11 Feb 2027); Rikugien/Marunouchi illuminations | All still on against official/primary ticketing (Live Nation SG, SingaporeGP, Ticketmaster SG, The Kallang/MBS, artsg.com, VisitSingapore, Ticket Oosumo, tobikan.jp, sapporo.travel). Post Malone NOT listed (remains CANCELLED). |
