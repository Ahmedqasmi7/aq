# Velario Rougeon "3 Things" 30s : status, QA log, finish plan
Run date: 2026-12-13. Not posted, not launched, nothing published.

## Verdict
The film is NOT rendered. This session ran in a cloud container with no access to your Mac:
no ~/Downloads (no footage, no "The Prime Asset" score), no Chrome (no Google Flow), and the
ElevenLabs connector here is the restricted one (speech only, no music). Rendering a 30s film
with no footage and no score would have meant shipping type over black, which fails Gate 2 on
sight, so I stopped at the parts that are real and reusable.

## Done
| Step | Result |
|---|---|
| 1 Awareness | Rougeon ACTIVE, 42 units, $40 sale / $49 compare-at, inventory policy CONTINUE. Hero stays Rougeon; no Aurus swap. |
| 2 Inventory | Blocked: ~/Downloads not reachable from this container. |
| 3 Gate 1 | Blocked: no clips. |
| 4 Flow | Blocked: no Chrome. Prompt pack written: SHOT-PROMPTS.md (12-15 clips, subject locks, avoid list). 0 credits spent. |
| 5 VO | DONE. ElevenLabs, voice "Grant - The Premium Narrator" (W2cdBod56VIbm57Ma8I9), eleven_v4, exact script, 2 takes. Take A 22.40s, take B 22.56s. 365 credits (~$0.07). Flow: https://elevenlabs.io/app/flows/nMW29fUr9zIahGRHYWbG . Not downloaded here (proxy blocks elevenlabsusercontent.com). |
| 5 Score | Blocked: no music generation available. Beat grid cannot be measured, and I will not assume a BPM. |
| 6-12 | Blocked on footage + score. |

Use take A (tighter, cleaner "Don't press that.").

## Decision log (made on your behalf)
1. Hero = Rougeon. Live Shopify shows it sellable; brand-brain note "Rougeon resting" is stale for ads (only affects Hybrid blends).
2. VO read verbatim from the brief: 51 words, not ~75. Padding to 75 would add claims or filler.
3. The open-loop line ("There are three things in this bottle. Only one is perfume.") takes 3.9s at natural pace. It cannot fit the 1.2-3.0s slot without a 2x speed-up. Fix: run the whole pre-drop VO block at 1.10x (inside your 1.15 cap) and let the VO set the act starts:

| Beat | Brief target | VO-locked target (take A @1.10x pre-drop) |
|---|---|---|
| Hook "Don't press that." | 0.0-1.2 | 0.0-1.3 |
| Open loop | 1.2-3.0 | 1.3-5.0 |
| 03 The name | 3.0-5.5 | 5.0-6.5 |
| 02 The story (4 whip cuts) | 5.5-8.5 | 6.5-9.4 |
| 01 The catch | 8.5-11.5 | 9.4-11.5 |
| Black beat (only silence) | 11.5-12.0 | 11.5-12.0 |
| Reveal on drop "This is Velario." | 12.0-14.5 | 12.0-14.5 |
| 35% OIL / 10+ HOURS / SMALL BATCH | 14.5-20.0 | 14.5-20.0 (VO at 14.6, 16.2) |
| THEY'LL ASK (no VO) | 20.0-24.5 | 20.0-24.5 |
| Price flip "Same scent family you love. Forty-nine dollars." (3.1s) | 24.5-27.0 | 24.5-27.6 |
| End card "Pay for the perfume. Not the logo." (2.2s) | 27.0-30.0 | 27.6-30.0 |
All boundaries still snap to the measured beat grid once the score exists.

Take A word timings (natural speed, seconds; use for caption cards):
Don't 0.16 | press 0.40 | that 0.72-1.24 || There 1.52 ... bottle 2.80-3.52 | Only 3.60 ... perfume 4.48-5.44 || Three 5.60 | the name 6.20-7.04 || Two 7.20 | billboard 7.84 | boutique 8.64 | rent 9.52-10.32 || And the rest 10.36-11.36 | Mostly 11.48 | alcohol 11.76-12.52 || This is Velario 12.94-14.08 || Thirty-five percent oil 14.16-15.60 || Ten-plus hours 15.68-16.96 || Same scent family you love 17.08-18.72 | Forty-nine dollars 18.80-20.16 || Pay for the perfume 20.24-21.44 | Not the logo 21.56-22.48

## Risks found (fix before launch)
1. Claim conflict [Certain]: the Rougeon PDP says "Longevity: Varies by skin, climate and application" and "concentration alone does not guarantee a fixed wear time". The ad says "10+ HOURS" flat. Meta reviewers and buyers who click through see the brand hedging its own headline claim. Either the PDP states 10+ hours (brand-brain lists it as a locked claim) or the ad softens. My call: update the PDP line to "10+ hours on most skin", keep the ad.
2. Shipping [Certain]: PDP says "Free standard U.S. shipping on every order". The ad's "Free US shipping on 2+" is safe now (it understates) but the PDP must change on Jan 1 or it contradicts the new rule.
3. Price [Certain]: ad shows $49, checkout shows $40 until Dec 31. Lower at checkout is fine; no change.
4. Brief says ~75 words; the exact script is 51 words, which leaves ~7s of VO-free picture (atelier + dinner). That is good for the THEY'LL ASK beat, not a problem.

## Hook verdict
Test Hook A first ("Your $495 perfume is mostly alcohol."): it lands the price anchor and the claim in second 1 and reads with sound off. B reads as clickbait (cheap register), C needs a face to work.

## Meta copy (unchanged from brief, checked against locked claims: PASS)
Primary text: Stop paying $495 for a logo. Rougeon: inspired by Baccarat Rouge 540 Extrait. 35% oil, 10+ hours, $49. 30-day returns.
Headline: Pay For The Perfume. $49
CTA: Shop Now
Tracking: paste the standard Meta UTM string from brand-brain 4b. Ad name: Rougeon | 3Things | Reel30 | <date>.

## Finish plan (one session, ~2-3 hours of agent time)
Run the same build brief in Claude Code on your Mac (local session, or attach the Mac to this cloud session through the Claude desktop app: Settings > Claude Code > Remote Control). That session has ~/Downloads, Chrome for Flow and your score. It should:
1. Download VO take A from the ElevenLabs flow above into ~/Downloads/velario-3things/audio/.
2. Inventory ~/Downloads, Gate 1, then generate only the missing beats from SHOT-PROMPTS.md.
3. Measure the score's BPM/drop, then cut to the VO-locked map above.
4. For the score: if "The Prime Asset" isn't in Downloads, generate it in Gemini or add the full ElevenLabs connector (https://api.elevenlabs.io/v1/mcp), which has music.

## Update: VO stem delivered
- audio/VO-Grant-takeA.mp3, audio/VO-Grant-takeB.mp3: raw takes.
- audio/Rougeon-3Things-VO-stem-30s.wav (48kHz mono) + .mp3: take A cut to the VO-locked map. Pre-drop block at 1.10x (0.0-11.1s), reveal line on 12.15s, 35% at 14.6s, 10+ hours at 16.4s, price line at 24.6s, end line at 27.6s, ending 29.7s. High-pass 80Hz, de-ess, +2dB at 4kHz, -1.5dB at 250Hz. -17.1 LUFS, -1.5 dBTP (stem level, set 10-12 dB over the bed at mix).
- Google Drive checked for footage or score: only vFairs work files and two untitled May Gemini clips. No Velario footage there.
