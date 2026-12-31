# NOMADE "Origin of a Scent" v2: QA report (Dec 31, 2026)

File: `Velario-Nomade-Origin-Of-A-Scent-9x16.mp4`. 1080x1920, 24 fps, 296 frames (12.33 s), H.264 plus AAC 320k, 37 MB.

## Measured
| Check | Result | Pass |
|---|---|---|
| Frame count / fps / aspect | 296 / 24 / 9:16 (248 reference frames plus a 48-frame end card) | Yes |
| Loudness | -14.0 LUFS integrated, -1.4 dBTP true peak, LRA 4.3 | Yes |
| A/V offset | Both streams start at 0.000 s; audio 12.333 s vs video 12.333 s | Yes (0 frames) |
| Main cuts vs beat grid (beats measured at 123 BPM) | f37 -21 ms, f54 +26, f78 +24, f102 +22, f114/115 drop +10/-32, f126 +21, f144 +26, f150 +19, f157 -28, f174 +18, f198 +16, f204 +22, f246 +13. All under 1 frame (41.7 ms) | Yes |
| Music drop on picture drop | Track drop at 4.75 s lands on f115 (the bubble burst) | Yes |
| Intro cuts (f5-f14, before the first tracked beat) | Within 47 ms of audio onsets | Yes |

## Looked at (frame by frame, all 296 frames on contact sheets, plus full-res checks)
- Bottle vs the Shopify photo, in the hero, macro and end card: proportions, gold collar, black sphere cap, amber liquid. Label legible: VELARIO, NOMADE, EXTRAIT DE PARFUM (ivory-white), 50ml, MADE IN USA. Label black was washed out in the render; fixed with a contrast curve that keeps the type bright.
- Inspired-by line: "INSPIRED BY LOUIS VUITTON OMBRÉ NOMADE" on the end card, over the real LV bottle, blurred so no logo or text can be read (f247-262), then a dissolve to the Velario bottle.
- $49 on the end card (not the $40 sale price). 35% OIL · 10+ HRS and wearvelario.com legible after the floor was darkened.
- Text never covers the label or a face (silhouettes have no text on them).
- No glitch effects. The black hold f150-155 and the ivory hold f198-203 copy the reference's structure (it holds black at 151-155 and white at 199-203).

## Fixed during QA
1. End-card floor too bright: the stat line and URL were low contrast. Floor darkened.
2. Label black lifted to olive grey in the hero and end card. Contrast curve applied; the first version dimmed the small type and was replaced.
3. Hard cut into the vortex. It now grows out of a point of light, as the reference does.
4. The film ended on a 1-frame white flash, and the encode dropped a frame (295 frames). Strobe removed; the end card holds to the last frame; 296 frames.
5. Two cuts were more than 1 frame off the beat (hero to macro, vortex burst). Retimed.

## Not checked / known flaws
- I cannot hear. Sync and loudness are measured, not listened to. Play it once with sound before posting.
- The bottle is a Blender 3D model with the real label texture, not AI or a photo (Gemini, HF and Mac Chrome were all blocked). Up close: slight denoise mottling in the amber liquid at the shoulders, and a light streak across "EXTRAIT" on the end card (the key-light reflection).
- The bottle-on-dune shot is Louis Vuitton's footage, unlicensed (see LICENSES.md). Swap it before any paid use.
- Google Flow could not be checked for existing clips: no access to your Chrome from this session.
- The profile gold-mist shot (7.2-8.2 s) is the slowest stretch: drifting dust only, about 1 s.
