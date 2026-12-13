# Velario-1635-Myths 45s: local run log (2026-12-13)
Status: NOT RENDERED. Nothing posted, published or launched.

## Blockers
1. Renderer: HyperFrames is not installed on the Mac and Claude Code's sandbox there blocks all network. The sandbox exception to install it was refused twice by the auto-mode safety check. No substitute renderer used (brief locks HyperFrames).
2. VO stem is on branch claude/epic-pasteur-fmjlnk; the Mac sandbox cannot reach GitHub.
3. Designer refs: retailer and image hosts blocked; only ref_real_creed_aventus.jpg exists locally.
4. Google Flow: no browser control in this session. 0 generations, 0 credits.

## Price and stock (2026-12-13)
BR540 Extrait 70ml $495 (Neiman Marcus, Bloomingdale's, Dillard's; Saks sold out) | Aventus 100ml $510 (creedboutique.com, Macy's) | Lost Cherry 100ml $630 (Sephora 2251148, Bloomingdale's, Dillard's) | Total $1,635.
Shopify: Rougeon 42, Aurus 40, Sin 10 (CONTINUE policy), Rose Xclusiv 61.

## Score: The_Prime_Asset.mp3 (60.58s)
- 92.3 BPM (period 0.650s), phase 0.036s, bar 2.600s. Brief assumed ~140.
- Breakdown 39.55-41.00s (about -30 dB); drop onset 41.00s.
- Music in-point 23.40s -> drop at film 17.600s = frame 528. VO "This is Velario" at 17.65s.
- Film downbeats: 1.99 4.59 7.19 9.79 12.39 14.99 17.59 20.19 22.79 25.39 27.99 30.59 33.19 35.79 38.39 40.99 43.59.
- Post-drop: repeat track 43.59-51.39 (3 bars) at a downbeat splice to fill 27.4s.

## Section starts snapped
01/05 4.59 | 02/05 9.79 | 03/05 13.04 (beat) | 04/05 15.64 (beat) | REVEAL 17.60 | 05/05 27.99 | FLIP 30.59 | CALLBACK 37.34 | END CARD 39.69-45.00

## Gate 1 picks (by content; Flow filenames do not match content)
| Slot | Clip | Src in-out | Verdict |
|---|---|---|---|
| Hook | HyperFrames checkout UI + real bottle photos | | needs refs |
| Question | Camera_rushing_down_empty_aisle_f57811ca | 0.0-1.3 @1.5x | PASS |
| Question tags | r3_br540 / r6_creed / r3_lostcherry | 0.5-1.1 | HOLD (ref gate) |
| 01/05 | billboard 7c589bb9, red carpet 54926ffd, r3_queue, r3_rope, rcpt_test_brass, r5_moneyrain | ~0.7s each | PASS |
| 02/05 cold | Alcohol_pouring_into_glass_cylinder_0e6c35d0 (ramp), bottling line 15b7dcf1 | 0.0-1.2, 0.8-1.6 | PASS (side angle) |
| 02/05 warm | Fragrance_oil_dissolving_in_alcohol_b2256ff3 | 0.2-1.0 | PASS |
| 03/05 | r6_brlabel slider creep | 0.4-2.4 | HOLD (ref gate) |
| 03/05 spray, 04/05 face, 05/05 dinner | none | | GAP (Flow) |
| Black beat | rc2_burn | 0.3-1.0 | PASS |
| Reveal | Oil_drop_hitting_liquid_pool_46e05c2a; Pouring_oil_into_perfume_bottle_4a76e189 | 0.0-1.1; 1.5-3.0 | PASS |
| Trio | Velario Rougeon/Aurus/Sin transparent PNGs, composite | | PASS |
| 35% OIL | Oil_drop_sinking_in_liquid_a7dbdac8 | 0.4-2.0 | PASS |
| 10+ HOURS | Man_resting_wrist_on_desk_02d99e96_1080p | 0.0-3.0 | PASS |
| SMALL BATCH | rcpt_v_wrist (amber pour, US flag); crimping f5adb2f1 | 0.5-2.5 | PASS |

Rejects: LV Ombre Nomade and Delina clips (not in cart); BR540 EDP clips incl. a $360 tag (wrong product/price); Velario beside BR540 at 1:1 (needs 1.4x); torn MFK-style box; duty-free mixed houses; Lost Cherry with juice over the label; partial luxury storefront name; smashing bottle; one of two conflicting Aventus renders.
Brand note: official Velario PNGs print EXTRAIT DE PARFUM in gold; spec says white. Kept the photo.

## Still needed from Flow
Wrist spray; direct-to-camera "Watch."; dinner "THEY'LL ASK"; optional top-down cold pour.

## Stills cut v1 (rendered in the cloud container, 2026-12-13)
Ahmed sent 20 real Velario product photos. With those plus the VO stem already in the repo, the film was built and rendered in the container with HyperFrames 0.10.40. Project: velario-1310/film-hf/. Exports: velario-1310/exports/.

| File | Length | Loudness |
|---|---|---|
| Velario-1635-Myths-45s-9x16.mp4 | 45.0s | -14.0 LUFS, peak -2.5 dBFS |
| Velario-1635-Myths-30s-9x16.mp4 | 29.5s (0-4.59, 17.6-27.99, 30.59-45) | -14.0 LUFS |
| Velario-1635-Myths-15s-9x16.mp4 | 15.0s (0-4.59, 17.6-20.9, 37.34-44.4) | -14.0 LUFS |
| Velario-1635-Myths-45s-4x5.mp4 | 45.0s (center crop, y 100-1450) | -14.0 LUFS |

Gate 2 checks:
- Reveal frame equals drop frame: frame 527 is black and frame 528 (17.600s) is the white flash into the trio. The boom in the bed is placed at 17.600s. PASS
- HyperFrames check: 0 errors. Remaining warnings: TikTok right-rail safe zone on some centered lines, and VO-locked lines under the read-time floor. Brand safe zones (top 12%, bottom 20%) are clear.
- MYTH stamp: punched on downbeats 4.59, 9.79, 13.04, 15.64 and 27.99, with a 2-frame freeze then a settle. One steel-blue moment: "MOSTLY ALCOHOL" at 11.5s. Two speed ramps: the reveal push and the flip whip.
- Claims: 35% oil, Extrait, 10+ hours, small batch made in USA, any 3 $129, singles $49, free US shipping on 2+, 30-day returns, "Inspired by your favorites." Designer names appear as text only, with verified prices, and with no logos or bottles. PASS
- Bottles: real product photos only, never morphed. Trio is Rougeon/Aurus/Sin. EXTRAIT DE PARFUM is white on the 1024px shots and gold-toned on the 2000px shots; the label spec is otherwise consistent.

Calls made (no-questions mode):
- No designer bottles: there are no real reference photos in the container, so the fallback is typographic price cards. That avoids the 1.4x height rule altogether.
- Score: The_Prime_Asset.mp3 is only on the Mac, so the bed was synthesized at 92.3 BPM with the same grid (pulse, stamp hits, silence from 16.9 to 17.6, a boom on the drop, a pad) and sidechained under the VO. Swap in the real track in a later pass.
- Glacial Indifference comes from the npm package typeface-glacial-indifference; Cinzel comes from Google Fonts.
- Not delivered: the direct-to-camera look, the wrist spray, the pour footage and the Alexa grade (they need footage), plus Hook B/C variants (hook verdict A was used).

## Hook variants (2026-12-13)
There was no Hook B/C copy anywhere in the repo or on the Mac, so I wrote it. Only the first 1.2s differs; the rest is the master.
- A (master, Velario-1635-Myths-45s-9x16.mp4): "YOUR $1,635 PERFUME IS / MOSTLY ALCOHOL."
- B (-HookB.mp4): "DON'T PRESS ADD TO CART. / NOT YET." It matches the VO "Don't press that."
- C (-HookC.mp4): "WHAT $1,635 ACTUALLY BUYS / MOSTLY THE NAME." First draft "A NAME. NOT A SCENT." was rejected as a false literal claim.
All three are at -14.0 LUFS. Lint: 0 errors.

## Reel cut v2 (footage-led) - 2026-12-13

Replaces the stills cut (moved to exports/stills-v1/ after it was rejected). Picture: 17 Gate 1 clips conformed to 1080x1920/30 (conform.py EDL), cut to The Prime Asset (92.3 BPM), kinetic type in HyperFrames, real Velario bottle cutouts on flip and end card.

| File | Length | Loudness | True peak |
|---|---|---|---|
| Velario-1635-Myths-45s-9x16.mp4 (Hook A) | 45.0s | -14.0 LUFS | -1.6 dB |
| Velario-1635-Myths-30s-9x16.mp4 | 29.5s | -14.1 LUFS | -1.6 dB |
| Velario-1635-Myths-15s-9x16.mp4 | 15.0s | -14.1 LUFS | -1.7 dB |
| Velario-1635-Myths-45s-4x5.mp4 | 45.0s | -14.0 LUFS | -1.6 dB |
| Velario-1635-Myths-45s-9x16-HookB.mp4 | 45.0s | -14.0 LUFS | -1.6 dB |
| Velario-1635-Myths-45s-9x16-HookC.mp4 | 45.0s | -14.0 LUFS | -1.6 dB |

Checks
- hyperframes check: 0 errors. Strike-through lines on myth 01/02 flagged text_occluded; intentional, marked data-layout-allow-occlusion.
- Drop frame: frames 526-527 black, frame 528 = white flash (luma 228), VELARIO wordmark lands 17.62s. Music drop onset measured ~17.62s.
- Safe zones: all type between 18% and 69% of frame height in 9x16.
- 4x5: center crop y 100-1450; contact sheet confirms cart, myth, answers, flip and end card all fit.
- Cutdowns: 30s = 0-4.59 + 17.6-27.99 + 30.59-45; 15s = 0-4.59 + 17.6-20.9 + 37.34-44.4. 12ms audio fades at joins, two-pass loudnorm plus limiter (first 30s pass peaked +1.5 dB, fixed).
- Claims on screen: 35% perfume oil, Extrait de Parfum, 10+ hours, small batch made in USA, any 3 for $129, singles $49, free US shipping on 2+, 30-day returns no questions asked, "Inspired by your favorites." No copy/clone/identical language. No designer bottles shown or relabeled (billboard clip shows a generic unbranded bottle).

Decisions logged (no-questions mode)
- Hook B/C swap the on-screen hook only; the VO still opens "Your $1,635 perfume is mostly alcohol." On-screen and VO differ for the first 1.2s in B/C. Acceptable for a hook test, but if B or C wins, re-record the first VO line to match.
- Hook B/C second line set in gold, not steel: steel blue stays reserved for the alcohol moment.
- Masters are ~71 MB (CRF high quality). Meta and TikTok accept them as is.
- Nothing posted, uploaded to ad platforms, or launched.

## Reel v3: beat-cut rebuild - 2026-12-13

Ahmed's feedback on v2: abrupt cut at "WATCH.", wrong bottles and a weak image at "Inspired by your favorites", weak end. He wants a high-energy beat-cut reel: each line challenges a belief and exposes the industry, Velario comes in seamlessly, with fast hyper-editing.

Rebuild
- Voiceover dropped: it set the slow 45s pace. Music-led, 32.5s, with on-screen type locked to the beat.
- Music: music.wav from 4.59s, so film 0 is a downbeat and the drop lands at 13.0s (frame 390 = white flash, verified).
- 61 shots, average 0.51s, cut on beats and half-beats. Strobe into the drop (shots shrink 0.4s to 1 frame). Speed-ups of 1.2x to 2x, punch zooms on every cut, impact zooms on downbeats, whip-ins (directional blur plus slide), shakes on the drop, $1,635, NAME? and NOT THE LOGO. Gold flash on $129.
- Sound effects (synthesized): riser into the drop, sub impacts at 13.0, 22.1 and 28.6, whooshes on whips, ticks on price slams.
- The 5 Velario hero videos (Aurus, Azur, Imagine, Nomade, Rougeon) replace the bottle cutouts and the trio image. The Sin bottle is no longer used.
- End card: Rougeon hero full-bleed with VELARIO / ANY 3 FOR $129 / WEARVELARIO.COM / FREE US SHIPPING ON 2+ · 30-DAY RETURNS, held 3.9s.

Script (on screen): YOU PAID $1,635 / MOSTLY ALCOHOL. / THE BILLBOARD? YOU PAID FOR IT. / THE RED CARPET? YOU PAID FOR IT. / THE NAME? THAT'S MOST OF THE PRICE. / SO WHAT'S ACTUALLY IN THE BOTTLE? / WATCH. / [drop] VELARIO / 35% PERFUME OIL / EXTRAIT DE PARFUM / 10+ HOURS ON SKIN / SMALL BATCH, MADE IN USA / INSPIRED BY YOUR FAVORITES. / $1,635 (struck) / ANY 3 / $129, FREE US SHIPPING ON 2+ / DON'T LOVE IT? SEND IT BACK. / PAY FOR THE PERFUME. NOT THE LOGO.

| File | Length | Loudness | True peak |
|---|---|---|---|
| Velario-1635-Reel-v3-32s-9x16.mp4 | 32.5s | -14.0 LUFS | -1.7 dB |
| Velario-1635-Reel-v3-15s-9x16.mp4 | 14.3s | -14.0 LUFS | -1.8 dB |
| Velario-1635-Reel-v3-32s-4x5.mp4 | 32.5s | -14.0 LUFS | -1.7 dB |

Notes
- Check: 0 errors. Remaining warnings: a few lines on screen under the reading-time floor (deliberate for this pace; the key offer repeats on the end card). Big words graze the YouTube Shorts right-edge UI zone mid-slam.
- "THAT'S MOST OF THE PRICE." is opinion-style rhetoric about the name or brand share of a designer price [Likely defensible, not a measured figure]. Swap it if legal wants a softer line.
- Not yet made for v3: Hook B/C variants. Make them once this cut is approved.
- reel3_picture.mp4 is rebuilt with tools/conform2.py, audio with tools/mix3.py, and the composition with tools/gen3.py.
- Nothing posted or launched.

## v4 QA (42.35s)
- 60 shots / 22 clips, no repeats. -14.0 LUFS. Rollercoaster pacing. Superseded by v5 on user note "starts slow with a hook and keeps getting faster".

## v5 QA (52.2s)
- Pacing law: avg cut 2.2s (hook) > 1.9 > 0.6 > 0.34 > 0.31 > 0.19 > climax 0.17 to 2 frames, freeze on "FOR?", silence, end card.
- Music: Prime Asset on rising rate curve 0.80x to 1.20x, two drops (VELARIO 21.29s, INSPIRED BY 35.23s), clock ticks accelerate with tempo, tick-only climax.
- VO: crafted take A + pickup "This is the perfume brand the designer houses don't want you to find." Gaps tighten 1.0 to 0.42x.
- Knockout see-through titles: $1,635, ALCOHOL., MOST OF YOUR MONEY., VELARIO, $129. 3D card transitions at 4.39, 7.56, 15.9, 35.23, 43.29.
- 147 shots / 21 clips, each clip one contiguous run, no repeats. QUEUE cropped to remove a storefront sign resembling a real brand.
- Claims: 35% perfume oil, Extrait, 10+ hours, small batch made in USA, inspired by, 1/6 of the cost (true: $49x6 < every cart bottle), any 3 $129, free US shipping on 2+, 30-day returns.

## v6 QA (52.5s)
- Original Requiem-style score from CC0 VSCO-2 CE orchestral samples (tools/score6.py): D-minor string ostinato, tempo 56 to 84 BPM (act 1), 92 to 138 BPM (act 2), VO punch words snapped to beats, timpani + bass drum + string stab on every punch, gong on the biggest. Hard silence before VELARIO and after NEXT?.
- Act 2 cut on the 16 uploaded premium clips. 46 shots, no repeats. -14.0 LUFS.

## v7 QA (audit of v6)
- Hook: $1,635 and ALCOHOL. knockouts now see-through (black at 50% / 45%), so the money and the pour show from frame 1 instead of a black screen.
- 23.3s to 26.2s: was dead black. Now a time-freeze on the wrist shot, slow push, fading to black under YOU... / OR THEM?.
- 20.7s: dark skin-texture shot replaced by the crowd-in-suits shot (bf95ab59 @4.7, slow-mo).
- Bug fixed: SO WHO CHOSE overlapped YOU WERE TAUGHT TO WANT at ~22s.
- Type up about 15%: captions 58 to 68px, large 76 to 86, lux 54 to 62, luxL 64 to 76, labels 34 to 42. Long lines split across two lines.
- Climax: the build restarts at "So...": violins climb an octave, timpani and snare rolls crescendo into NEXT?. Loudness per second at 44/45/46/46.5s: -19.5 / -18.7 / -17.6 / -14.1 dB (v6 dipped to -21).
- Known, not changed: 52.5s is long for paid. Next: a 22s cutdown.
