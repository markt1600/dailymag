# The Table Ledger

Machine-readable memory for "The Table" — The Diary's standing strip on
Singapore's newest openings. Extracted to `state/table-ledger.json` by
`tools/extract_state.py`, maintained by `tools/table_ledger.py`, and gated by
`tools/validate.py`.

**Why this file exists (editor, 21 Sep 2026 — reader-reported).** Kuro Kare
ran in Nos. 97, 99, 105 and 109. Assaggi was named in eighteen issues, most of
them as "still unreviewed". The spec had said "rotate venues each issue" since
No. 35 and told the desk to track them in the Coverage Ledger, but a Coverage
Ledger row is advice a fresh session may or may not read, and the Issue Log's
own receipts ("Katsu by Kyu, played out" in No. 75) were followed by two more
runs. Exactly the Undercurrent problem: a rotation rule in prose prevents
nothing. A venue's history has to be a *row*, and the row has to be a *gate*.

## The law

* **A venue's Table life is TWO runs**: the opening run (now open / too new to
  call) and ONE verdict run (the first real reviews, a Michelin nod, a second
  outlet). After the second run its Status becomes `SPENT` and the gate bars it.
* **The two runs are at least SEVEN issues apart.** A venue that ran in No. 97
  may not return before No. 104; a run that "revisits" a week later is the
  repetition the reader complained about, whatever the peg.
* **The bar covers the WHOLE Table section** — body, chatter, sceptic and the
  "on the bench" strip — not just the lead paragraph. "Still on the shelf"
  mentions are how the drift happened. The sources block (`.fn`) is exempt, so
  a "not repeated here" note may still name a venue.
* **Only the editor reinstates.** A third run needs Status `REINSTATED` with
  the reason in the note (a closure, a star, a scandal). The build never sets
  it. The gate allows one run under `REINSTATED`, after which the updater
  returns the row to `SPENT`.
* **`CLOSED` bars a venue outright** regardless of run count (the editor's
  call — e.g. a venue that has shut).
* **Mark venues in the markup.** From No. 110 every venue the Table covers is
  written `<b class="venue">Name</b>` on its first mention. The updater reads
  those marks to add new rows; the gate fails a Table with none.

## Maintenance (automatic)

After the build passes validation, run
`python3 tools/table_ledger.py build/meridianNN.html NN` — it records the run
for every venue found in the Table section (known keys anywhere in its text,
plus every new `.venue` mark), adds rows for new venues, and flips Status
(`OPEN`→`SPENT` at two runs, `REINSTATED`→`SPENT` after the reinstated run).
Then `tools/extract_state.py` regenerates the JSON. The build may edit a new
row's Note to record the peg; it may not change a Status.

Columns: Venue (display name) · Key (the string the gate matches on — a
distinctive proper noun, matched case-insensitively on word boundaries,
diacritics folded) · Runs (issue numbers) · Status · Checked · Note.

## Table Venues

| Venue | Key | Runs | Status | Checked | Note |
|---|---|---|---|---|---|
| Assaggi (Neil Road) | Assaggi | 66, 67, 68, 70, 72, 75, 76, 78, 82, 85, 87, 89, 91, 92, 95, 101, 103, 109 | SPENT | 21 Sep 2026 (archive scan) | Eighteen mentions since No. 66, most as "still unreviewed" — the definition of drift. Do not list again until a review exists AND the editor reinstates. |
| Kuro Kare (Havelock II) | Kuro Kare | 97, 99, 105, 109 | SPENT | 21 Sep 2026 (archive scan) | The reader-reported repeat: four runs in thirteen issues. Verdict spent — Eatbook, Time Out both quoted in No. 109. |
| Le Ju Xuan (Marina Bay Sands) | Le Ju Xuan | 95, 99, 102, 105, 109 | SPENT | 21 Sep 2026 (archive scan) | Five mentions, never reviewed, no published price. |
| Tian Tian (Jewel flagship) | Tian Tian | 75, 76, 92, 99, 102, 103, 109 | SPENT | 21 Sep 2026 (archive scan) | Verdict printed in No. 109 — peg spent. |
| Árō (Mohamed Sultan Road) | Árō | 107, 115 | SPENT | 21 Sep 2026 (archive scan) | Ran once, No. 107, as TOO NEW. Second run allowed from No. 114 with a real review. |
| Foura (Gardens by the Bay) | Foura | 50, 51, 52, 55, 59, 68, 74, 79, 93, 96, 97, 101, 106 | SPENT | 21 Sep 2026 (archive scan) |  |
| Hikiniku to Come | Hikiniku to Come | 17, 20, 27, 28, 32, 34, 93, 106 | SPENT | 21 Sep 2026 (archive scan) | Retired in No. 28; re-used in No. 32 (corrected in No. 33); back again in 93 and 106. |
| Unagi Yondaime Kikukawa | Kikukawa | 99, 106 | SPENT | 21 Sep 2026 (archive scan) |  |
| Casa Lola | Casa Lola | 88, 97, 105 | SPENT | 21 Sep 2026 (archive scan) |  |
| Katsu by Kyu | Katsu by Kyu | 64, 66, 67, 70, 73, 75, 79, 84, 102, 105 | SPENT | 21 Sep 2026 (archive scan) | Issue Log No. 75 already called it "played out" — it ran twice more. |
| Noor (River Valley) | Noor | 104, 112 | SPENT | 21 Sep 2026 (archive scan) |  |
| Osteria Mozza | Osteria Mozza | 95, 98, 103, 104 | SPENT | 21 Sep 2026 (archive scan) |  |
| Sushidan | Sushidan | 54, 57, 59, 84, 93, 96, 104 | SPENT | 21 Sep 2026 (archive scan) |  |
| Toriei (Cuppage Plaza) | Toriei | 96, 100, 104 | SPENT | 21 Sep 2026 (archive scan) |  |
| Mom's Touch (South Bridge Road) | Mom's Touch | 87, 92, 95, 97, 101, 103 | SPENT | 21 Sep 2026 (archive scan) |  |
| Tembusu (Botanic Gardens) | Tembusu | 81, 82, 86, 87, 91, 92, 101, 103 | SPENT | 21 Sep 2026 (archive scan) |  |
| Behind Clay | Behind Clay | 47, 50, 51, 53, 57, 101 | SPENT | 21 Sep 2026 (archive scan) |  |
| LINKUS 临家 | LINKUS | 65, 66, 69, 70, 98, 101 | SPENT | 21 Sep 2026 (archive scan) |  |
| The City Bakery (Mandarin Gallery) | The City Bakery | 76, 80, 85, 89, 100 | SPENT | 21 Sep 2026 (archive scan) |  |
| Torikizoku | Torikizoku | 27, 28, 57, 59, 100 | SPENT | 21 Sep 2026 (archive scan) |  |
| ASIN | ASIN | 17, 34, 96 | SPENT | 21 Sep 2026 (archive scan) |  |
| POP Bakery by POP MART | POP Bakery | 54, 60, 62, 63, 69, 70, 71, 73, 77, 83, 86, 92 | SPENT | 21 Sep 2026 (archive scan) |  |
| Sushi Ryujiro | Sushi Ryujiro | 67, 77, 78, 81, 82, 86, 88, 91 | SPENT | 21 Sep 2026 (archive scan) |  |
| Loulouca (Ann Siang) | Loulouca | 61, 69, 70, 86, 88 | SPENT | 21 Sep 2026 (archive scan) |  |
| Xava Skybar (National Gallery) | Xava | 61, 63, 65, 66, 73, 75, 81, 82, 85, 88 | SPENT | 21 Sep 2026 (archive scan) | No food verdict across ten mentions. |
| Chin Mee Chin (Nex) | Chin Mee Chin | 87 | OPEN | 21 Sep 2026 (archive scan) |  |
| IM QALB (Tampines Mall) | IM QALB | 85, 120 | SPENT | 21 Sep 2026 (archive scan) |  |
| Blue Box Café by Tiffany & Co. | Blue Box | 47, 49, 50, 51, 52, 55, 60, 62, 84 | SPENT | 21 Sep 2026 (archive scan) |  |
| Charcoal Grill Shinpachi | Shinpachi | 64, 68, 70, 72, 75, 76, 78, 80, 83 | SPENT | 21 Sep 2026 (archive scan) |  |
| Liora | Liora | 65, 66, 68, 72, 73, 75, 76, 79, 83 | SPENT | 21 Sep 2026 (archive scan) | No critical verdict across nine mentions. |
| Butter Town Breakfast Club | Butter Town | 80 | OPEN | 21 Sep 2026 (archive scan) |  |
| Chimichanga | Chimichanga | 80 | OPEN | 21 Sep 2026 (archive scan) |  |
| Niku Niku Oh!! Kome | Niku Niku | 77 | OPEN | 21 Sep 2026 (archive scan) |  |
| Jing Studio | Jing Studio | 67, 73 | SPENT | 21 Sep 2026 (archive scan) |  |
| Rituel | Rituel | 71, 112 | SPENT | 21 Sep 2026 (archive scan) |  |
| Tavola Aperta | Tavola Aperta | 60, 62, 71 | SPENT | 21 Sep 2026 (archive scan) |  |
| 1887 by André | 1887 by André | 69, 130 | SPENT | 21 Sep 2026 (archive scan) |  |
| Milli (Sky Dining) | Milli | 17, 27, 28, 32, 34, 56, 59, 68 | SPENT | 21 Sep 2026 (archive scan) |  |
| Seroja | Seroja | 63, 130 | SPENT | 21 Sep 2026 (archive scan) |  |
| Sio Pasta | Sio Pasta | 28, 63 | SPENT | 21 Sep 2026 (archive scan) |  |
| Tonkatsu Daiki | Tonkatsu Daiki | 26, 63 | SPENT | 21 Sep 2026 (archive scan) |  |
| Sushi Tenrai | Sushi Tenrai | 61 | OPEN | 21 Sep 2026 (archive scan) |  |
| Yi Man Fen Dessert (313 Somerset) | Yi Man Fen | 47, 51, 55, 58, 60 | SPENT | 21 Sep 2026 (archive scan) |  |
| Mensho X (Raffles Place) | Mensho X | 41, 47, 49, 50, 52, 55, 59 | SPENT | 21 Sep 2026 (archive scan) |  |
| Ginza Sushi Arai | Ginza Sushi Arai | 58 | OPEN | 21 Sep 2026 (archive scan) |  |
| Jiin Omakase | Jiin | 24, 27, 58 | SPENT | 21 Sep 2026 (archive scan) |  |
| Visitors Café | Visitors Café | 58 | OPEN | 21 Sep 2026 (archive scan) |  |
| FreakyNoods | FreakyNoods | 51, 52, 54, 56 | SPENT | 21 Sep 2026 (archive scan) |  |
| Nomad Kitchen | Nomad Kitchen | 160 | OPEN | 12 Nov 2026 | Taman Jurong Market &amp; Food Centre; seven-country hawker stall, Eatbook 8.5/10, 27 Oct 2026. <b>Distinct from NoMad @ Hilton above &mdash; different venue, different people, no relation.</b> |
| NoMad @ Hilton | NoMad | 56, 162 | SPENT | 12 Nov 2026 | <b>No. 160 was recorded here in error and has been removed:</b> the match was the substring &ldquo;NoMad&rdquo; inside <b>Nomad Kitchen</b>, an unrelated Taman Jurong hawker stall covered in No. 160. This venue did not appear in No. 160. The key is a substring trap &mdash; check it by eye whenever a new venue&rsquo;s name contains it. |
| Rolls Izakaya | Rolls Izakaya | 56 | OPEN | 21 Sep 2026 (archive scan) |  |
| Sam Sam Sam | Sam Sam Sam | 47, 50, 51, 54 | SPENT | 21 Sep 2026 (archive scan) |  |
| Bouillon Gavroche | Bouillon Gavroche | 17, 28, 34, 47, 53 | SPENT | 21 Sep 2026 (archive scan) |  |
| Sukiyaki Jin (Les Amis Group) | Sukiyaki Jin | 17, 47, 49, 50, 53 | SPENT | 21 Sep 2026 (archive scan) |  |
| Hi Stranger (Neil Road) | Hi Stranger | 37 | OPEN | 21 Sep 2026 (archive scan) | Ran in No. 37. |
| Jellyfish | Jellyfish | 33, 34 | SPENT | 21 Sep 2026 (archive scan) |  |
| People People Brewing | People People Brewing | 33 | OPEN | 21 Sep 2026 (archive scan) |  |
| Souper Tang | Souper Tang | 33 | OPEN | 21 Sep 2026 (archive scan) |  |
| Keming Bing Sat | Keming Bing Sat | 31 | OPEN | 21 Sep 2026 (archive scan) |  |
| Mozmoji | Mozmoji | 31 | OPEN | 21 Sep 2026 (archive scan) |  |
| Park Side | Park Side | 31 | OPEN | 21 Sep 2026 (archive scan) |  |
| Steak Gatz | Steak Gatz | 31 | OPEN | 21 Sep 2026 (archive scan) |  |
| Amor (Amoy Street) | Amor | 26 | OPEN | 21 Sep 2026 (archive scan) |  |
| Centro | Centro | 24 | OPEN | 21 Sep 2026 (archive scan) |  |
| Dumpling Darlings | Dumpling Darlings | 24 | OPEN | 21 Sep 2026 (archive scan) |  |
| Satori | Satori | 24 | OPEN | 21 Sep 2026 (archive scan) |  |
| Geumdwaeji Sikdang | Geumdwaeji | 23 | OPEN | 21 Sep 2026 (archive scan) |  |
| Mukai | Mukai | 110, 117 | SPENT | No. 110 build | opening run — record the peg here |
| Bari Bari Grand | Bari Bari Grand | 110, 118 | SPENT | No. 110 build | opening run — record the peg here |
| Les Canons | Les Canons | 110, 124 | SPENT | No. 110 build | opening run — record the peg here |
| Yamamoto’s Hamburg | Yamamoto’s Hamburg | 111, 119 | SPENT | No. 111 build | opening run — record the peg here |
| AO (Claymore Drive) | AO (Claymore | 119, 127 | SPENT | No. 119 build | opening run — Cloud Restaurant Group, Araki Takeshi ex-Esora; reviewed 4/5 by a paying diner |
| Decker Barbecue | Decker Barbecue | 111, 121 | SPENT | No. 111 build | opening run — record the peg here |
| Jeju Haenyeo | Jeju Haenyeo | 111, 126 | SPENT | No. 111 build | opening run — record the peg here |
| Miura | Miura | 111, 138 | SPENT | No. 111 build | opening run — record the peg here |
| Kimpson’s Table | Kimpson’s Table | 112, 120 | SPENT | No. 112 build | opening run — record the peg here |
| Kappo Suguru | Kappo Suguru | 112, 126 | SPENT | No. 112 build | opening run — record the peg here |
| Cloudmills | Cloudmills | 113, 123 | SPENT | No. 113 build | opening run — record the peg here |
| GAMJA | GAMJA | 113, 130 | SPENT | No. 113 build | opening run — record the peg here |
| Marymount Bakehouse | Marymount Bakehouse | 113, 127 | SPENT | No. 113 build | opening run — record the peg here |
| Kali Kali | Kali Kali | 113, 123 | SPENT | No. 113 build | opening run — record the peg here |
| OJEJE | OJEJE | 113, 122 | SPENT | No. 113 build | opening run — record the peg here |
| Elijah Pies | Elijah Pies | 114, 123 | SPENT | No. 114 build | opening run — record the peg here |
| LingZhi Greens | LingZhi Greens | 114, 138 | SPENT | No. 114 build | opening run — record the peg here |
| Gepuk Guys | Gepuk Guys | 114 | OPEN | No. 114 build | opening run — record the peg here |
| Kiap Kiap Chicken Club & Bar | Kiap Kiap Chicken Club & Bar | 114, 130 | SPENT | No. 114 build | opening run — record the peg here |
| BlackTree | BlackTree | 114 | OPEN | No. 114 build | opening run — record the peg here |
| Fico at Tanjong Beach Club | Fico at Tanjong Beach Club | 115, 127 | SPENT | No. 115 build | opening run — record the peg here |
| Whuchu | Whuchu | 115, 135 | SPENT | No. 115 build | opening run — record the peg here |
| Moutai House | Moutai House | 115, 131 | SPENT | No. 115 build | opening run — record the peg here |
| Maison Yoshoku | Maison Yoshoku | 116, 123 | SPENT | No. 116 build | opening run — record the peg here |
| Bomul Samgyetang | Bomul Samgyetang | 116, 152 | SPENT | No. 116 build | opening run — record the peg here |
| Shared Table | Shared Table | 116, 124 | SPENT | No. 116 build | opening run — record the peg here |
| VE/LA | VE/LA | 116, 130 | SPENT | No. 116 build | opening run — record the peg here |
| The Singapore Martini Club | The Singapore Martini Club | 116 | OPEN | No. 116 build | opening run — record the peg here |
| Nyonya Next Door | Nyonya Next Door | 116, 149 | SPENT | No. 116 build | opening run — record the peg here |
| rei by Janice Wong | rei by Janice Wong | 116, 154 | SPENT | No. 116 build | opening run — record the peg here |
| Nice Noodle | Nice Noodle | 117, 134 | SPENT | No. 117 build | opening run — record the peg here |
| Lulu’s Lounge | Lulu’s Lounge | 117, 129 | SPENT | No. 117 build | opening run — record the peg here |
| Joylion Buffet Hotpot | Joylion Buffet Hotpot | 117 | OPEN | No. 117 build | opening run — record the peg here |
| Tanica | Tanica | 118, 129 | SPENT | No. 118 build | opening run — record the peg here |
| Soup Curry by Ki-Setsu | Soup Curry by Ki-Setsu | 120, 136 | SPENT | No. 120 build | opening run — record the peg here |
| KOKO Kawane | KOKO Kawane | 121, 131 | SPENT | No. 121 build | opening run — record the peg here |
| Jomaru | Jomaru | 122 | OPEN | No. 122 build | opening run — record the peg here |
| Little Rituals | Little Rituals | 122 | OPEN | No. 122 build | opening run — record the peg here |
| Yerba Yerba | Yerba Yerba | 122 | OPEN | No. 122 build | opening run — record the peg here |
| I’m Donut? | I’m Donut? | 123, 130 | SPENT | No. 123 build | opening run — record the peg here |
| Molly Tea | Molly Tea | 124, 131 | SPENT | No. 124 build | opening run — record the peg here |
| Um Yong Baek | Um Yong Baek | 124, 149 | SPENT | No. 124 build | opening run — record the peg here |
| Sansok | Sansok | 125, 134 | SPENT | No. 125 build | opening run — record the peg here |
| Dolpan Hwajoo | Dolpan Hwajoo | 125, 136 | SPENT | No. 125 build | opening run — record the peg here |
| AiFOKATO | AiFOKATO | 125, 134 | SPENT | No. 125 build | opening run — record the peg here |
| Noci Bakehouse | Noci Bakehouse | 125, 133 | SPENT | No. 125 build | opening run — record the peg here |
| Food Opera | Food Opera | 125, 133 | SPENT | No. 125 build | opening run — record the peg here |
| Torimitsu | Torimitsu | 126, 137 | SPENT | No. 126 build | opening run — record the peg here |
| Tanuki Raw | Tanuki Raw | 126, 137 | SPENT | No. 126 build | opening run — record the peg here |
| Wok & Toast | Wok & Toast | 126, 165 | SPENT | No. 126 build | opening run — record the peg here |
| O/SIO | O/SIO | 127, 141 | SPENT | No. 127 build | opening run — record the peg here |
| Blue Label Tavern | Blue Label Tavern | 128, 140 | SPENT | No. 128 build | opening run — record the peg here |
| Base Gelato | Base Gelato | 128, 141 | SPENT | No. 128 build | opening run — record the peg here |
| Accompany Coffee | Accompany Coffee | 128, 157 | SPENT | No. 128 build | opening run — record the peg here |
| Din Tai Fung | Din Tai Fung | 128, 157 | SPENT | No. 128 build | opening run — record the peg here |
| Pull by TPG | Pull by TPG | 128, 147 | SPENT | No. 128 build | opening run — record the peg here |
| Sophia | Sophia | 129 | OPEN | No. 129 build | opening run — record the peg here |
| Vincenzo Capuano | Vincenzo Capuano | 129, 209 | SPENT | No. 129 build | opening run — record the peg here |
| Viva Lavender | Viva Lavender | 129 | OPEN | No. 129 build | opening run — record the peg here |
| Kee’s Restaurant & Bar | Kee’s Restaurant & Bar | 132 | OPEN | No. 132 build | opening run — record the peg here |
| Skosh | Skosh | 132 | OPEN | No. 132 build | opening run — record the peg here |
| Soft Order | Soft Order | 132, 140 | SPENT | No. 132 build | opening run — record the peg here |
| Borderlessbutter | Borderlessbutter | 132, 163 | SPENT | No. 132 build | opening run — record the peg here |
| Spicy Hubby | Spicy Hubby | 132, 139 | SPENT | No. 139 build | No. 132 the opening run; No. 139 the verdict run, exactly seven issues on — the first reviews are in and all three were filed within 48 hours of opening, two of them hosted. Spent. |
| Osteria Da Su | Osteria Da Su | 133, 140 | SPENT | No. 133 build | opening run — record the peg here |
| Tokyo Onigiri | Tokyo Onigiri | 133, 140 | SPENT | No. 133 build | opening run — record the peg here |
| Creamie Sippies | Creamie Sippies | 133, 154 | SPENT | No. 133 build | opening run — record the peg here |
| Tandem Co | Tandem Co | 134, 191 | SPENT | No. 134 build | opening run — record the peg here |
| Yogeek | Yogeek | 134, 147 | SPENT | No. 134 build | opening run — record the peg here |
| Shi Tang by Mahota Kitchen | Shi Tang by Mahota Kitchen | 134 | OPEN | No. 134 build | opening run — record the peg here |
| Rogs Race | Rogs Race | 134 | OPEN | No. 134 build | opening run — record the peg here |
| Petra | Petra | 135, 145 | SPENT | No. 135 build | opening run — record the peg here |
| Saikyo Pasta | Saikyo Pasta | 135, 143 | SPENT | No. 135 build | opening run — record the peg here |
| Shirazi | Shirazi | 135, 149 | SPENT | No. 135 build | opening run — record the peg here |
| Birds of a Feather | Birds of a Feather | 135 | OPEN | No. 135 build | opening run — record the peg here |
| Your Mother’s House | Your Mother’s House | 136, 143 | SPENT | No. 136 build | opening run — record the peg here |
| The CHOYA Ginza Bar Singapore | The CHOYA Ginza Bar Singapore | 136, 143 | SPENT | No. 136 build | opening run — record the peg here |
| Shan Li You | Shan Li You | 137, 150 | SPENT | No. 137 build | opening run — record the peg here |
| Curry Popo | Curry Popo | 137 | OPEN | No. 137 build | opening run — record the peg here |
| Calendar Coffee | Calendar Coffee | 137, 150 | SPENT | No. 137 build | opening run — record the peg here |
| Rawr Cafe | Rawr Cafe | 138, 149 | SPENT | No. 138 build | opening run — record the peg here |
| Matsuya | Matsuya | 138, 146 | SPENT | No. 138 build | opening run — record the peg here |
| Bar Middle | Bar Middle | 139 | OPEN | No. 139 build | First run — opened June 2026, surfaced in the October round-ups; Chope 5.0 from one review. Peg for a second run would be a real critical consensus. |
| Rolls Handroll Izakaya | Rolls Handroll Izakaya | 139 | OPEN | No. 139 build | First run — opened July 2026; no Chope rating and no reviews at all. Peg for a second run would be any verdict on execution. |
| Faber Side Cafe & Cellar | Faber Side Cafe & Cellar | 139, 154 | SPENT | No. 139 build | First run — opened October 2026; three Chope votes, service 5.0 against food 4.0. Peg for a second run would be a reviewed kitchen. |
| Age.3 | Age.3 | 141, 148 | SPENT | No. 141 build | opening run — record the peg here |
| Hama-Sushi | Hama-Sushi | 141, 160 | SPENT | No. 141 build | opening run — record the peg here |
| Sodeng Jeju | Sodeng Jeju | 142, 164 | SPENT | No. 142 build | opening run — record the peg here |
| Tofu G | Tofu G | 142 | OPEN | No. 142 build | opening run — record the peg here |
| A Bar Called Bar | A Bar Called Bar | 142 | OPEN | No. 142 build | opening run — record the peg here |
| Bonsoir at Ma Cuisine | Bonsoir at Ma Cuisine | 142 | OPEN | No. 142 build | opening run — record the peg here |
| Après Gelato | Après Gelato | 143 | OPEN | No. 143 build | opening run — record the peg here |
| BFF | BFF | 144, 152 | SPENT | No. 144 build | opening run — record the peg here |
| JR Pizzeria | JR Pizzeria | 144 | OPEN | No. 144 build | opening run — record the peg here |
| Woksta | Woksta | 144, 153 | SPENT | No. 144 build | opening run — record the peg here |
| 7 Paintings | 7 Paintings | 144 | OPEN | No. 144 build | opening run — record the peg here |
| Dough | Dough | 145 | OPEN | No. 145 build | opening run — record the peg here |
| Sogurt | Sogurt | 145, 165 | SPENT | No. 145 build | opening run — record the peg here |
| SHAO @ Dempsey | SHAO @ Dempsey | 145, 159 | SPENT | No. 145 build | opening run — record the peg here |
| Xiao Jiao Tian | Xiao Jiao Tian | 146, 154 | SPENT | No. 146 build | opening run — record the peg here |
| Foca Kumpir | Foca Kumpir | 146, 163 | SPENT | No. 146 build | opening run — record the peg here |
| Ng Kuan Chilli Pan Mee | Ng Kuan Chilli Pan Mee | 146, 154 | SPENT | No. 146 build | opening run — record the peg here |
| Postboy Coffee | Postboy Coffee | 147 | OPEN | No. 147 build | opening run — record the peg here |
| Cafe Yasuragi | Cafe Yasuragi | 147 | OPEN | No. 147 build | opening run — record the peg here |
| Cafe Nesuto | Cafe Nesuto | 147, 202 | SPENT | No. 147 build | opening run — record the peg here |
| OVER | OVER | 148, 155 | SPENT | No. 148 build | opening run — record the peg here |
| Casa Mori | Casa Mori | 148, 169 | SPENT | No. 148 build | opening run — record the peg here |
| HANDO | HANDO | 148, 155 | SPENT | No. 148 build | opening run — record the peg here |
| Nook Coffee | Nook Coffee | 150 | OPEN | No. 150 build | opening run — record the peg here |
| Yee3 | Yee3 | 150, 157 | SPENT | No. 150 build | opening run — record the peg here |
| Terumbu by Orang Laut SG | Terumbu by Orang Laut SG | 151, 193 | SPENT | No. 151 build | opening run — record the peg here |
| Sakana Hikaru | Sakana Hikaru | 151 | OPEN | No. 151 build | opening run — record the peg here |
| Tan Ser Seng Herbal Soup | Tan Ser Seng Herbal Soup | 151, 166 | SPENT | No. 151 build | opening run — record the peg here |
| Terumbu | Terumbu | 151, 193 | SPENT | No. 151 build | opening run — record the peg here |
| Sushiro | Sushiro | 151 | OPEN | No. 151 build | opening run — record the peg here |
| PS.Cafe Harding | PS.Cafe Harding | 151 | OPEN | No. 151 build | opening run — record the peg here |
| SHAO | SHAO | 152, 159 | SPENT | No. 152 build | opening run — record the peg here |
| Mr. CHEESECAKE | Mr. CHEESECAKE | 152, 159 | SPENT | No. 152 build | opening run — record the peg here |
| Nekobushi | Nekobushi | 153, 161 | SPENT | No. 153 build | opening run — record the peg here |
| Woodsmen by Cut Butchery | Woodsmen by Cut Butchery | 153, 161 | SPENT | No. 153 build | opening run — record the peg here |
| Warmhouse Nasi Lemak | Warmhouse Nasi Lemak | 155, 171 | SPENT | No. 155 build | opening run — record the peg here |
| Menya Saku | Menya Saku | 155 | OPEN | No. 155 build | opening run — record the peg here |
| HanBroth | HanBroth | 156, 169 | SPENT | No. 156 build | opening run — record the peg here |
| The Hokkien Mee Club | The Hokkien Mee Club | 156, 194 | SPENT | No. 156 build | opening run — record the peg here |
| ODD Ramen & Diner | ODD Ramen & Diner | 156, 194 | SPENT | No. 156 build | opening run — record the peg here |
| Greenwood Fish Market | Greenwood Fish Market | 156, 166 | SPENT | No. 156 build | opening run — record the peg here |
| Earworm | Earworm | 156, 163 | SPENT | No. 156 build | opening run — record the peg here |
| JJAN | JJAN | 157, 164 | SPENT | No. 157 build | opening run — record the peg here |
| HI BOWL | HI BOWL | 157, 184 | SPENT | No. 157 build | opening run — record the peg here |
| Three Bowls | Three Bowls | 157, 169 | SPENT | No. 157 build | opening run — record the peg here |
| Cranki Patisserie | Cranki Patisserie | 158, 166 | SPENT | No. 158 build | opening run — record the peg here |
| Casa Osteria | Casa Osteria | 158 | OPEN | No. 158 build | opening run — record the peg here |
| AhMah’s Legacy | AhMah’s Legacy | 158 | OPEN | No. 158 build | opening run — record the peg here |
| Habibi Kebs | Habibi Kebs | 159 | OPEN | No. 159 build | opening run — record the peg here |
| Mala Mia | Mala Mia | 160, 170 | SPENT | No. 160 build | opening run — record the peg here |
| Yeah Gelato | Yeah Gelato | 160 | OPEN | No. 160 build | opening run — record the peg here |
| Soi Stories | Soi Stories | 160, 175 | SPENT | No. 160 build | opening run — record the peg here |
| Casa Vostra | Casa Vostra | 161, 170 | SPENT | No. 161 build | opening run — record the peg here |
| Ma Cuisinette | Ma Cuisinette | 161 | OPEN | No. 161 build | opening run — record the peg here |
| Good Luck Bagels | Good Luck Bagels | 162 | OPEN | No. 162 build | opening run — record the peg here |
| Peach Blossoms | Peach Blossoms | 162 | OPEN | No. 162 build | opening run — record the peg here |
| Yaya Lorong | Yaya Lorong | 162 | OPEN | No. 162 build | opening run — record the peg here |
| Chi Spacca Singapore | Chi Spacca Singapore | 163 | OPEN | No. 163 build | opening run — record the peg here |
| Hippopotato | Hippopotato | 163, 191 | SPENT | No. 163 build | opening run — record the peg here |
| Reference Room Cafe | Reference Room Cafe | 164 | OPEN | No. 164 build | opening run — record the peg here |
| Kemuri Coffee Co. | Kemuri Coffee Co. | 164 | OPEN | No. 164 build | opening run — record the peg here |
| Sohaus | Sohaus | 164 | OPEN | No. 164 build | opening run — record the peg here |
| Khao Boi | Khao Boi | 165 | OPEN | No. 165 build | opening run — record the peg here |
| Café Artévo | Café Artévo | 165 | OPEN | No. 165 build | opening run — record the peg here |
| Tan Ser Seng | Tan Ser Seng | 166 | OPEN | No. 166 build | opening run — record the peg here |
| RUXU | RUXU | 167 | OPEN | No. 167 build | opening run — record the peg here |
| LONGJING | LONGJING | 167 | OPEN | No. 167 build | opening run — record the peg here |
| Herng Hao Chi Hokkien Mee | Herng Hao Chi Hokkien Mee | 167, 209 | SPENT | No. 167 build | opening run — record the peg here |
| Sol & Manta | Sol & Manta | 167 | OPEN | No. 167 build | opening run — record the peg here |
| Bagel Chef | Bagel Chef | 167 | OPEN | No. 167 build | opening run — record the peg here |
| Pugners Dining | Pugners Dining | 168 | OPEN | No. 168 build | opening run — record the peg here |
| Sagye Lite | Sagye Lite | 168 | OPEN | No. 168 build | opening run — record the peg here |
| BB.Q Chicken | BB.Q Chicken | 168, 197 | SPENT | No. 168 build | opening run — record the peg here |
| Lobang | Lobang | 171, 178 | SPENT | No. 171 build | opening run — record the peg here |
| That Place | That Place | 171 | OPEN | No. 171 build | opening run — record the peg here |
| British Hainan | British Hainan | 172 | OPEN | No. 172 build | opening run — record the peg here |
| Stamford Social | Stamford Social | 172, 185 | SPENT | No. 172 build | opening run — record the peg here |
| MUTED Gelato | MUTED Gelato | 172 | OPEN | No. 172 build | opening run — record the peg here |
| Hot Burg | Hot Burg | 173, 193 | SPENT | No. 173 build | opening run — opened 26 Oct, The Star Vista; Eatbook only |
| Bonchon | Bonchon | 173, 182 | SPENT | No. 173 build | opening run — ION Orchard return announced for Dec 2026 (DFD 22 Nov) |
| Hansang Korean Family Restaurant | Hansang Korean Family Restaurant | 173 | OPEN | No. 173 build | opening run — relocated to Great World (DFD 24 Nov) |
| MODU | MODU | 174, 181 | SPENT | No. 174 build | opening run — record the peg here |
| Kindle Cafe | Kindle Cafe | 174, 181 | SPENT | No. 174 build | opening run — record the peg here |
| CUDITO | CUDITO | 174, 183 | SPENT | No. 174 build | opening run — record the peg here |
| Onori | Onori | 175 | OPEN | No. 175 build | opening run — record the peg here |
| Hong Jiu Claypot | Hong Jiu Claypot | 175, 186 | SPENT | No. 175 build | opening run — record the peg here |
| Da Shi Jia Big Prawn Mee | Da Shi Jia Big Prawn Mee | 175 | OPEN | No. 175 build | opening run — record the peg here |
| Roasting Plant Coffee | Roasting Plant Coffee | 176, 188 | SPENT | No. 176 build | opening run — record the peg here |
| Hawkers’ Street | Hawkers’ Street | 176, 186 | SPENT | No. 176 build | opening run — record the peg here |
| Makkee Dessert | Makkee Dessert | 176, 186 | SPENT | No. 176 build | opening run — record the peg here |
| Chock Full Of Beans | Chock Full Of Beans | 176 | OPEN | No. 176 build | opening run — record the peg here |
| Revolver | Revolver | 177 | OPEN | No. 177 build | opening run — record the peg here |
| SAUS | SAUS | 177 | OPEN | No. 177 build | opening run — record the peg here |
| Watcha Matcha | Watcha Matcha | 177, 188 | SPENT | No. 177 build | opening run — record the peg here |
| Seoul Tofu | Seoul Tofu | 178 | OPEN | No. 178 build | opening run — record the peg here |
| Binge | Binge | 178 | OPEN | No. 178 build | opening run — record the peg here |
| The Community Coffee | The Community Coffee | 178 | OPEN | No. 178 build | opening run — record the peg here |
| Camellia Guizhou Cuisine | Camellia Guizhou Cuisine | 179 | OPEN | No. 179 build | opening run — record the peg here |
| Chick-fil-A | Chick-fil-A | 179, 190 | SPENT | No. 179 build | opening run — record the peg here |
| OGOG: GO | OGOG: GO | 179 | OPEN | No. 179 build | opening run — record the peg here |
| Charlie’s Tea | Charlie’s Tea | 179 | OPEN | No. 179 build | opening run — record the peg here |
| Beauty in The Pot | Beauty in The Pot | 180, 193 | SPENT | No. 180 build | opening run — record the peg here |
| Pretty Good Club | Pretty Good Club | 180 | OPEN | No. 180 build | opening run — record the peg here |
| Ling’s Patisseries | Ling’s Patisseries | 180 | OPEN | No. 180 build | opening run — record the peg here |
| Lantine | Lantine | 180 | OPEN | No. 180 build | opening run — record the peg here |
| BOOSA Gelato | BOOSA Gelato | 181, 195 | SPENT | No. 181 build | opening run — record the peg here |
| Si Yan Teochew Dining | Si Yan Teochew Dining | 181, 189 | SPENT | No. 181 build | opening run — record the peg here |
| Sushi Tachi | Sushi Tachi | 182, 190 | SPENT | No. 182 build | opening run — record the peg here |
| Somewhere Nice | Somewhere Nice | 182, 193 | SPENT | No. 182 build | opening run — record the peg here |
| Bao Zhi Lin Dessert | Bao Zhi Lin Dessert | 182 | OPEN | No. 182 build | opening run — record the peg here |
| Legendary Hong Kong | Legendary Hong Kong | 182 | OPEN | No. 182 build | opening run — record the peg here |
| Jean-Pierre | Jean-Pierre | 183, 190 | SPENT | No. 183 build | opening run — record the peg here |
| YenneY Express | YenneY Express | 183 | OPEN | No. 183 build | opening run — record the peg here |
| 88 Desserts | 88 Desserts | 183 | OPEN | No. 183 build | opening run — record the peg here |
| Auntie Peng Banana Pie | Auntie Peng Banana Pie | 183 | OPEN | No. 183 build | opening run — record the peg here |
| Ducoo | Ducoo | 184 | OPEN | No. 184 build | opening run — record the peg here |
| Fung Yi Delights | Fung Yi Delights | 184 | OPEN | No. 184 build | opening run — record the peg here |
| TamJai Mixian | TamJai Mixian | 184 | OPEN | No. 184 build | opening run — record the peg here |
| Lumu Kitchen & Bar | Lumu Kitchen & Bar | 185, 198 | SPENT | No. 185 build | opening run — record the peg here |
| Brew:33 | Brew:33 | 185 | OPEN | No. 185 build | opening run — record the peg here |
| Goodbye, Alibi | Goodbye, Alibi | 185 | OPEN | No. 185 build | opening run — record the peg here |
| Yo-Chi | Yo-Chi | 185 | OPEN | No. 185 build | opening run — record the peg here |
| Far East Fried Chicken | Far East Fried Chicken | 187, 208 | SPENT | No. 187 build | opening run — record the peg here |
| Hot Crush | Hot Crush | 187, 194 | SPENT | No. 187 build | opening run — record the peg here |
| Xian Zhuo Handmade | Xian Zhuo Handmade | 187 | OPEN | No. 187 build | opening run — record the peg here |
| Botanica | Botanica | 187 | OPEN | No. 187 build | opening run — record the peg here |
| Marumori Cafe | Marumori Cafe | 188, 207 | SPENT | No. 188 build | opening run — record the peg here |
| Niang Lu Guan Guan | Niang Lu Guan Guan | 188 | OPEN | No. 188 build | opening run — record the peg here |
| Xing Yue Xuan | Xing Yue Xuan | 189, 196 | SPENT | No. 189 build | opening run — record the peg here |
| Thunder Chicken | Thunder Chicken | 189, 202 | SPENT | No. 189 build | opening run — record the peg here |
| The Food Place by Food Republic | The Food Place by Food Republic | 189 | OPEN | No. 189 build | opening run — record the peg here |
| Little NOLA | Little NOLA | 190, 207 | SPENT | No. 190 build | opening run — record the peg here |
| ANMOK | ANMOK | 190 | OPEN | No. 190 build | opening run — record the peg here |
| Mr William’s Hojiak Fire | Mr William’s Hojiak Fire | 190 | OPEN | No. 190 build | opening run — record the peg here |
| Drip & Melt Dessert Bar | Drip & Melt Dessert Bar | 190 | OPEN | No. 190 build | opening run — record the peg here |
| Busan Pork Soup | Busan Pork Soup | 191 | OPEN | No. 191 build | opening run — record the peg here |
| Unlucky Day | Unlucky Day | 191 | OPEN | No. 191 build | opening run — record the peg here |
| Fieldnotes | Fieldnotes | 192, 201 | SPENT | No. 192 build | opening run — record the peg here |
| BŌTO | BŌTO | 192, 211 | SPENT | No. 192 build | opening run — record the peg here |
| The Daily Fiesta | The Daily Fiesta | 192 | OPEN | No. 192 build | opening run — record the peg here |
| Canette Wine Club | Canette Wine Club | 192 | OPEN | No. 192 build | opening run — record the peg here |
| Reference Room | Reference Room | 194 | OPEN | No. 194 build | second run of the venue logged as Reference Room Cafe (No. 164); peg: open, watches from S$5,000, F ZINE 2 Dec — editor to merge rows (SPENT after this run) |
| 1910 Bistro | 1910 Bistro | 195, 207 | SPENT | No. 195 build | opening run — record the peg here |
| Nasty Cookie | Nasty Cookie | 195 | OPEN | No. 195 build | opening run — record the peg here |
| Kushi Japanese Dining | Kushi Japanese Dining | 196 | OPEN | No. 196 build | opening run: MacPherson buffet S$54.90, HungryGoWhere review 14 Dec |
| Saizeriya | Saizeriya | 196 | OPEN | No. 196 build | opening run: Tiong Bahru Plaza outlet opened 17 Dec, S$9 lunch sets (single-sourced) |
| YAYAYA | YAYAYA | 197 | OPEN | No. 197 build | opening run — record the peg here |
| Sip Sip | Sip Sip | 197 | OPEN | No. 197 build | opening run — record the peg here |
| Lumu Cafe | Lumu Cafe | 198 | OPEN | No. 198 build | opening run — record the peg here |
| OverEasy | OverEasy | 198, 206 | SPENT | No. 198 build | verdict run No. 206: second diner, 98 Punggol Way (#01-232), 200 seats. |
| Taste of Grace | Taste of Grace | 198 | OPEN | No. 198 build | opening run — record the peg here |
| Yalong Bay Chinese Restaurant | Yalong Bay Chinese Restaurant | 199 | OPEN | No. 199 build | opening run — record the peg here |
| The Ceylonese Affair | The Ceylonese Affair | 199 | OPEN | No. 199 build | opening run — record the peg here |
| Layali Turkish & Mediterranean Restaurant | Layali Turkish & Mediterranean Restaurant | 200 | OPEN | No. 200 build | opening run — record the peg here |
| R Slice by Roberta’s | R Slice by Roberta’s | 200 | OPEN | No. 200 build | opening run — record the peg here |
| Mochi Momo | Mochi Momo | 200 | OPEN | No. 200 build | opening run — record the peg here |
| M Stand | M Stand | 201, 211 | SPENT | No. 201 build | opening run — record the peg here |
| Pierre Hermé Paragon | Pierre Hermé Paragon | 201 | OPEN | No. 201 build | opening run — record the peg here |
| Greens & Grains | Greens & Grains | 201 | OPEN | No. 201 build | opening run — record the peg here |
| MAiSEN | MAiSEN | 202 | OPEN | No. 202 build | opening run — record the peg here |
| The Porridge Shop | The Porridge Shop | 202 | OPEN | No. 202 build | opening run — record the peg here |
| Mary Grace | Mary Grace | 202 | OPEN | No. 202 build | opening run — record the peg here |
| Slow Bakes | Slow Bakes | 203 | OPEN | No. 203 build | opening run — record the peg here |
| Kacha Cafe | Kacha Cafe | 203 | OPEN | No. 203 build | opening run — record the peg here |
| Rare Sip | Rare Sip | 203 | OPEN | No. 203 build | opening run — record the peg here |
| Bronzo Pasta Bar | Bronzo Pasta Bar | 203 | OPEN | No. 203 build | opening run — record the peg here |
| Halmea Gukbab | Halmea Gukbab | 203 | OPEN | No. 203 build | opening run — record the peg here |
| Original Burger Co. | Original Burger Co. | 204 | OPEN | No. 204 build | opening run — record the peg here |
| Autumn Coffee Bar | Autumn Coffee Bar | 204 | OPEN | No. 204 build | opening run — record the peg here |
| Rainbow Rice House | Rainbow Rice House | 204 | OPEN | No. 204 build | opening run — record the peg here |
| Redhill Old Ming Kee Bak Chor Mee | Redhill Old Ming Kee Bak Chor Mee | 204 | OPEN | No. 204 build | opening run — record the peg here |
| Zhen Shun | Zhen Shun | 204 | OPEN | No. 204 build | opening run — record the peg here |
| Konditori | Konditori | 205 | OPEN | No. 205 build | opening run — record the peg here |
| JPOT | JPOT | 205 | OPEN | No. 205 build | opening run — record the peg here |
| All Things Hainanese | All Things Hainanese | 205 | OPEN | No. 205 build | opening run — record the peg here |
| Curry Kong | Curry Kong | 205 | OPEN | No. 205 build | opening run — record the peg here |
| Chi Spacca | Chi Spacca | 206 | OPEN | No. 206 build | SECOND run in substance: first ran No. 163 as &ldquo;Chi Spacca Singapore&rdquo; (row above); peg = bookings open, first diners 26 Jan. Editor to merge rows and mark SPENT. |
| Tutto | Tutto | 206 | OPEN | No. 206 build | opening run: third outlet, VivoCity #02-01/02 (single-sourced). |
| Orus | Orus | 208 | OPEN | No. 208 build | opening run — record the peg here |
| Last Call Society | Last Call Society | 208 | OPEN | No. 208 build | opening run — record the peg here |
| ONE.85 Big Prawn Mee | ONE.85 Big Prawn Mee | 209 | OPEN | No. 209 build | opening run — record the peg here |
| The Smok Hous Destination | The Smok Hous Destination | 210 | OPEN | No. 210 build | opening run — record the peg here |
| Aubette | Aubette | 210 | OPEN | No. 210 build | opening run — record the peg here |
| Hokkien Fried Prawn Mee | Hokkien Fried Prawn Mee | 210 | OPEN | No. 210 build | opening run — record the peg here |
| STA Western | STA Western | 210 | OPEN | No. 210 build | opening run — record the peg here |
