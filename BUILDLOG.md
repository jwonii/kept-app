# Kept — Build Log

*Every real decision, bug, and before/after — stamped with its version. This file doubles as the reel shot list (see reels_plan.md §Production system and what_to_include_on_reels.md for per-version shot checklists). Newest entries on top.*

Format per entry: date · version · what happened · **reel-ability** rating (🎬 = filmable story).

---

## 2026-07-23 (overnight) · v0.4 — the boards come alive (`versions/kept_v0.4_boards_live.html`)

- Boards are now a real state machine, not a picture of one. Tap an empty cell → capture flow opens pre-aimed at that number → keeping it **fills the cell with your photo**. Complete all 9 → the stamp appears and the board *waits* → **Deal the next board** archives it as a room trophy and deals 9 fresh feasibility-checked cells. The whole loop from the spec, playable. 🎬🎬 (film: fill the last 3 cells of 우리들의 7월 live — №386, №233, №77 — completion stamp lands, deal next, then cut to the room where the trophy just appeared on the ledge)
- **Wild slot works**: keep any ◆ rare that isn't a required cell (№590 finding money, №731 double rainbow) and the wild fills with it. 🎬
- **Reroll works**: arm it (one per board), tap the cell you hate, it swaps to a feasible number and burns the reroll.
- **Lucky board detects lines** (rows/cols/diagonals) and fires prize tiers — 1 line → dated stamp, 2 lines → frame, blackout → the big unlock — with the earned chips flipping to ✓.
- **BUG #3 — the test that failed because the app was right.** 🎬🎬 My logic test asserted "keeping №58 earns the 1-line prize." It failed with "2 lines earned." Cause: №233 sits on BOTH the circle board and the lucky board — one keep fills both simultaneously — and it had silently completed the 777·415·233 diagonal two steps earlier. The engine counted correctly; *my mental model of my own board was wrong.* Kept the behavior (one moment filling two boards feels great), fixed the test. Perfect on-camera beat: "테스트가 실패했는데, 버그가 아니라 내가 내 보드를 못 읽은 거였다."
- Capture result card now reports board consequences inline: "Kept. №77 joins your index. ▦ circle board cell filled · BOARD COMPLETE — savor it, then deal the next."

## 2026-07-23 (overnight) · v0.3 — recap player + real PNG story cards (`versions/kept_v0.3_recap.html`)

- Ported the reel-format recap player into the paper UI: color-card beat (1.1s) ↔ photo beat (1.5s), segmented progress bars, tap to play/pause, loops. Built from the newest 5 keeps, so the recap changes as you capture. 🎬 (film the same recap before/after keeping a new moment — it re-edits itself)
- **The story-card export is real.** Not a mockup toast: a 1080×1920 canvas renders the entry color, the rasterized artwork in a white print frame, the wrapped EN title + KR subtitle, your note in quotes, the `kept.` wordmark + date — and downloads an actual PNG. Pipeline: SVG string → Blob URL → Image → canvas → PNG. 🎬🎬 (tap → real file appears in Downloads → open it full screen; "the mockup exports real story cards")
- Wrote a word-wrap routine for canvas (canvas has no native text wrapping). Verified headlessly: longest catalog title (№415, 11 words) wraps to 3 lines and never collides with the note zone.
- Design constraint logged: `ctx.font` falls back to system sans when Pretendard isn't installed — real app embeds the font, mockup accepts the fallback.
- No bugs this round; the risky part (SVG→canvas tainting) didn't bite because our SVGs are self-contained blobs, no external refs. Noted for the reel: *this exact pipeline is what the iOS app does with AVFoundation instead.*

## 2026-07-23 · v0.2 — GREENLIGHT & the paper rebuild begins

- Full product discussion concluded (rarity tiers, three layers, boards + wild slot + manual deal-next, lucky board, global minting + communal films, room with shelf/volumes/minimi/radio, free-function-forever, EN/KR). Spec frozen in `kept_concept.md`.
- Name changed Savor → **Kept**. v0.1 concept doc archived to `versions/kept_concept_v0.1_savor.md`.
- 30-entry catalog sample written (`catalog_sample.md`) — EN/KR transcreation tone bar set. 🎬 (Phase-2 grind reels: writing the remaining ~120 on camera)
- Paper-UI rebuild of the mockup started: light "field guide" theme + dark toggle, OKLCH 300-color system, boards, room. Teaching annotations (`TEACH:` comments) embedded for Jaywon's on-camera hand-fixes. 🎬🎬 (the "AI가 만든 UI vs 내가 고친 UI" series starts here — v0.0 is the "before" forever)

## 2026-07-22 · v0.0 — the AI first draft (frozen: `versions/kept_v0.0.html`)

- Watched the source reel frame-by-frame (ffmpeg extraction), sampled the exact band colors per card: `#C53534` red, `#394A91` indigo, `#52C6A8` mint, `#585A8E` slate violet, `#E27F6A` salmon, `#FF7613` orange, `#575671` dusty violet. 🎬 (№002: "I sampled the palette pixel-for-pixel from the reel that started this")
- Built the 6-screen dark-theme mockup in one pass: Today / Catalog / Detail+wall / Capture / Collection / Recap player. This is the "AI-flavored UI" specimen — uniform rounded cards, pill chips, dark chrome. Honest critique of it is reel №002's spine. 🎬🎬
- **BUG #1 — the one-dot universe.** 🎬🎬🎬 All procedural card art (moons, stars, rain) rendered as a single floating dot on an empty field. Cause: the hand-rolled seeded random generator collapsed to a constant — `(s*233280+9301) % 233280` is always `9301` for integer s, so every "random" star, raindrop, and bush stacked on the same coordinates. Fix: replaced with mulberry32. The moment of the fix, every card bloomed at once. Perfect visual before/after; comprehensible to non-coders in one sentence ("my random numbers weren't random").
  - Replay: load `kept_v0.0.html` with the old rng pasted back vs. fixed.
- **BUG #2 — art escaping its frame.** 🎬🎬 SVG artwork ignored its container size (no width/height rules on bare `<svg>`), so night skies overflowed and the color band printed *on top of* the photos. Fix: global svg sizing + overflow clipping + a "wide crop window" system so portrait art composes correctly inside wide cards (subjects recomposed into the visible strip per motif).
- Verified every flow in-browser (capture → collection increment → recap playback, paywall sheet). Screenshot set exists in session archive.

## Reel-able assets banked so far

- `versions/kept_v0.0.html` — the untouchable "before"
- Sampled-palette story (reel frames → hex codes)
- BUG #1 (one-dot universe) and BUG #2 (escaping art) — real, replayable, visual
- This log itself — "I keep a build log" is good persona texture
