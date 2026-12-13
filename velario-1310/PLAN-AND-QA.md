# Velario 45s "Who decided it's worth $1,635?" : plan, verified data, QA log
Run date: 2026-12-13. Nothing posted, published or launched.

## Status
Film NOT rendered. Same wall as the 30s Rougeon build: this session is a cloud container with no
access to your Mac (no ~/Downloads footage or score, no Chrome for Google Flow or real bottle photos),
and the connected ElevenLabs connector is speech-only. Done here: price verification, stock, cart lock,
VO, beat map, bottle specs, shot pack. The local-run task card carries the rest.

## 1. Verified cart (prices read 2026-12-13)
| Designer bottle (size in brief) | Brief price | Verified US list | Source |
|---|---|---|---|
| MFK Baccarat Rouge 540 Extrait 70ml / 2.4oz | $495 | **$495** | neimanmarcus.com/p/maison-francis-kurkdjian-baccarat-rouge-540-extrait-de-parfum-2-4-oz-prod203310173 ; saksfifthavenue.com/product/maison-francis-kurkdjian-baccarat-rouge-540-extrait-de-parfum-0400095879372.html |
| Creed Aventus EDP 100ml / 3.3oz | $410 | **$510** | creedboutique.com/products/aventus ; macys.com/shop/product/creed-aventus-3.3-oz.?ID=11821666 |
| Tom Ford Lost Cherry EDP 100ml / 3.4oz | $405 | **$630** | sephora.com/product/lost-cherry-P436489?skuId=2251148 ($405 is the 50ml at tomfordbeauty.com) |
| **Total** | $1,310 | **$1,635** | |

Decision: the brief's $1,310 fails the "on-screen total must equal the verified sum" lock ($410 matches no Aventus size; $405 is Lost Cherry 50ml). Kept the stated 100ml/70ml sizes and moved the total to **$1,635**. Bigger gap, stronger hook, and it survives a fact-check comment. Every "$1,310" in copy, VO, captions and filenames becomes $1,635. VO says "over sixteen hundred dollars" (true for $1,635).
Alternative if you prefer the 50ml framing: 35ml BR540 Extrait $320 + Aventus 50ml $380 + Lost Cherry 50ml $405 = $1,105. Not used: BR540 Extrait has no 50ml, so sizes would be mismatched.

## 2. Stock (Shopify, live) and trio lock
| Velario | Inspired by | Units | Status |
|---|---|---|---|
| Rougeon | BR540 | 42 | in stock |
| Aurus | Aventus | 40 | in stock |
| Sin | Lost Cherry | **10** | in stock, LOW |
| Bench: Rose Xclusiv 61, Nomade 57, Aqua 32, Savage 20, Timber 8 | | | all in stock |
Trio locked: Rougeon / Aurus / Sin. Risk [Certain]: Sin has 10 units and inventory policy CONTINUE, so a trio ad oversells into backorder within ~10 trio orders. Reorder Sin before spend scales, or swap the third slot to Rose Xclusiv (Delina Exclusif) with 61 units. End card line must match the final cart.

## 3. VO script (as recorded, ~95 words)
Don't press that. / Who decided this is worth over sixteen hundred dollars? / Expensive means advertised. You're paying for the name. The billboard. The rent. / Strength is oil. And most perfume? Mostly alcohol. / You keep the bottle. You wear what's inside. / Watch. / This is Velario. / Thirty-five percent oil. True extrait strength. Ten-plus hours on skin. Small batch. Made in the USA. / They'll ask. Let them wonder. / Inspired by your favorites. Extrait strength. Any three, a hundred twenty-nine. Don't love it? Send it back. / Pay for the perfume. Not the logo.
Changes vs brief: "thirteen hundred" -> "over sixteen hundred" (verified total). "Your favorites." -> "Inspired by your favorites." (bare "your favorites" over a $129 price reads as selling the originals; designer-inspired lock).

## 4. Claims check
- Velario: 35% oil, Extrait de Parfum, 10+ hours, any 3 $129, singles $49 (not shown), small batch made in USA, 30-day returns ("DON'T LOVE IT? SEND IT BACK. 30 DAYS."), free US shipping on 2+. PASS.
- Industry: verified prices only, "mostly alcohol" generic, cost structure line, "you keep the bottle". PASS.
- Watch item [Likely]: myth 04 "You can't get that scent for less" + "Watch." edges toward "same scent". Keep the end card's INSPIRED BY line on screen and never use "same/identical". PASS as written.
- PDP conflict [Certain] (carried over): Velario PDPs say longevity "varies" and that concentration "does not guarantee a fixed wear time", while the ad says 10+ HOURS. Align the PDP.

## 5. Bottle specs (from retailer descriptions; MUST be verified against 2-3 real photos in the local run)
- BR540 Extrait 70ml: heavy faceted crystal-style flacon with deep red juice (the brand calls it "a brilliant red robe"), gold cap, gold label band reading MAISON FRANCIS KURKDJIAN / BACCARAT ROUGE 540 / EXTRAIT DE PARFUM. Verify cap shape and facet pattern from photos.
- Creed Aventus 100ml: tall clear-glass flacon with black/smoked lower section, silver cap, horse-rider emblem, CREED AVENTUS label. Verify cap and gradient from photos. (Creed hardware is silver; that is correct for THEIR bottle, the gold rule applies to Velario only.)
- Tom Ford Lost Cherry 100ml: deep cherry-red lacquered rectangular flacon, pale-pink label (per Sephora "pale-pink label, the color of cherry blossoms"), gold-tone plaque, TOM FORD / LOST CHERRY. Verify cap and label layout from photos.
- Velario (all three): bible spec unchanged; SKU name ROUGEON / AURUS / SIN below the wordmark.

## 6. VO and VO-locked timing map
ElevenLabs "Grant - The Premium Narrator", eleven_v4, 2 takes (A 38.32s, B 39.12s), 621 credits (~$0.11). Flow: https://elevenlabs.io/app/flows/PlUIW6B6RkyFmy8KFmAm
Stem: audio/Velario-1310-VO-stem-45s.wav (48kHz mono) + .mp3, take A. Pre-drop block at 1.09x (cap 1.15). High-pass 80Hz, de-ess, +1dB 180Hz warmth, -1.5dB 300Hz, +2dB 4kHz presence, short room, reverb throw on "logo." -16.7 LUFS / -1.5 dBTP stem level (sits 10-12 dB over the bed at mix).

| Beat | Brief target | VO-locked |
|---|---|---|
| Hook "Don't press that." | 0.0-1.2 | 0.0-1.2 |
| Question "Who decided...sixteen hundred dollars?" | 1.2-3.0 | 1.2-4.7 (line is 3.4s) |
| 01/05 Expensive means better | 3.0-7.0 | 4.7-9.7 |
| 02/05 Stronger means pricier | 7.0-10.5 | 9.7-13.3 |
| 03/05 The bottle is the luxury | 10.5-14.0 | 13.3-15.9 |
| 04/05 Can't get it for less, "Watch." | 14.0-17.0 | 15.9-17.0 |
| Black beat (only silence) | 17.0-17.5 | 16.9-17.6 measured silence |
| Reveal on drop "This is Velario." | 17.5-21.0 | 17.5-20.9 (VO 17.65) |
| 35% / EXTRAIT / 10+ / SMALL BATCH | 21.0-27.0 | 20.9-28.4 (VO 20.9, 22.45, 24.05, 25.8) |
| 05/05 Nobody will notice, "They'll ask. Let them wonder." | 27.0-32.0 | 28.4-30.5 |
| The flip (6.8s line) | 32.0-37.0 | 30.5-37.3 |
| Callback "Pay for the perfume. Not the logo." | 37.0-40.0 | 37.3-40.0 (throw tail to 39.8) |
| End card (music only) | 40.0-45.0 | 40.0-45.0 |
Why: the brief's slots are shorter than its own lines at natural pace (question 3.4s in a 1.8s slot; flip line 6.8s in 5s). VO is the spine; picture follows. All boundaries still snap to the measured beat grid.

## 7. Hook verdict
Test Hook A first ("Your $1,635 perfume is mostly alcohol."): price anchor plus claim in second 1, works on mute. B reads as clickbait; C needs a face.

## 8. Meta copy (total corrected)
Primary: Who decided your perfume is worth $1,635? Velario: designer-inspired extraits, 35% oil, 10+ hours. Any 3 for $129. 30-day returns.
Headline: Pay For The Perfume. Any 3 $129
CTA: Shop Now. Claims check: PASS.
Files on export: Velario-1635-Myths-*.mp4 (renamed from 1310 to match the verified total).
