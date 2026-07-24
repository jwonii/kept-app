# Kept — Build Log

*Every real decision, bug, and before/after — stamped with its version. This file doubles as the reel shot list (see reels_plan.md §Production system and what_to_include_on_reels.md for per-version shot checklists). Newest entries on top.*

Format per entry: date · version · what happened · **reel-ability** rating (🎬 = filmable story).

---

## 2026-07-23 · v0.17 — sound & place (`versions/kept_v0.17_sound_place.html`)

- **Kept Sounds in the capture flow**: a ♪ row beside the film presets — 무음/빗소리/파도/밤공기 — attaches an ambient bed to the keep. The **Apple Music chip teaches the licensing model in-product**: tap it and the toast explains "앱 안에서만 재생돼요 — 내보내기엔 Kept Sounds가 실려요." The legal architecture as UX copy. 🎬
- **The recap has a soundtrack now — and it actually plays.** The soundtrack row defaults to your newest keep's sound; press play and the synthesized ambience starts with the beats, pauses with them, stops on close. The recap went from silent film to film. 🎬🎬 (film with sound ON — the rain starting exactly as the first card fades in)
- **📍 Place**: opt-in per capture, off by default, neighborhood-only ("정확한 위치는 저장 안 함 · 동네까지만" printed right on the toggle). Keeps carry it to the timeline (📍성수동 · Jul 23) and onto the story-card PNG. **Place badges**: two keeps in the same neighborhood → "📍 성수동 keeper ×2" in gold above the timeline. 🎬
- Licensing strategy locked in the concept doc (three lanes: Kept Sounds burn-in / MusicKit in-app-only / commercial music added IG-side after export) + **KR 위치정보법 LBS-provider filing flagged as a launch prerequisite**.
- Verified headless: sound chips + teaching chip, loc toggle, keep carries snd+loc, timeline markers, badge math (성수동 ×2), recap soundtrack defaulting + ambient start/stop on play/pause. No new bugs.

## 2026-07-23 · v0.16 — game-feel Today + the skill's first caged run (`versions/kept_v0.16_gamefeel_today.html`)

- **The day rises to meet you**: entering Today plays a section-by-section rise — nudges, invitation, week, circle — 10px lift, 320ms, 55ms stagger. 🎬 The numbers came from the newly installed **ui-ux-pro-max skill's database** used the *caged* way: no `--design-system` generation (our system is locked), just `--domain ux` and `--domain gsap` queries — which corrected my instinct ("8–16px offset reads as fade, not slide"; my earlier fan used 26px, this uses 10).
- **다시 뽑기 — the invitation is a deck now.** Tap "changes daily · ↻" and a fresh invitation deals in from the pool of feasible commons, family label and colors following. The daily card became a drawable card. 🎬
- **Keeper counter pops** on every tick during event nights — 1.18× scale pulse per increment.
- **Pressed states everywhere** — the skill's CRITICAL-tier touch rule we'd been violating app-wide: every tappable (.btn/.chip/.crow/cells/.pick/.aud/...) now compresses to .97 on press. One selector, whole app feels more physical. 🎬 (good honest beat: "설치한 스킬이 첫 지적을 했다 — 눌림 피드백이 없다고")
- Verified: invite rotates only within common officials, dynamic family label, click target follows the rotation, FX safe headless.

## 2026-07-23 · v0.15 — game-feel boards (`versions/kept_v0.15_gamefeel_boards.html`)

- The Boards tab got the room's game-language: **calm juice, no casino.** Every effect is a one-shot FX flag consumed by the next render — the pattern is 6 flags and ~15 lines of CSS keyframes:
  - **Deal-in**: on load (and every re-deal after archiving) the 9 cells deal onto the board card-by-card, 45ms apart, dropping in with a slight rotation. 🎬 (open the tab cold — the boards *arrive*)
  - **Fill stamp**: keeping a moment stamps its photo into the cell with the same scale-punch as the capture card, plus a **gold ring pulse** radiating out. 🎬
  - **Line sweep**: completing a lucky-board line pulses its three cells in sequence (0/90/180ms) — you can *see* the line being drawn; the closing cell gets stamp + sweep together. 🎬🎬
  - **The slam**: board completion no longer politely appears — the Complete stamp **slams in** (rotate-scale from above) and the whole board settles with one soft bounce. 🎬🎬 (fill the last cell and don't talk)
  - **Wild glow**: the wild slot breathes gold on a 3.2s cycle; filling it fires the ring pulse.
- Cross-board detail: №233 filling both boards stamps the circle cell and sweeps the lucky diagonal in the same frame — the BUG #3 discovery, now visible as choreography.
- Verified headless: stagger delays (0–360ms deal, 0/90/180 sweep), one-shot consumption (second render is clean), just+linewin combo on the closing cell, wild pulse class, slam+settle, re-deal after archive. No app bugs; one test-regex too strict (the closing cell rightly carries two classes).

## 2026-07-23 · v0.14 — room betterment (`versions/kept_v0.14_room_betterment.html`) — autonomous pass, standing approval

- **The book/shelf overlap, explained and fixed**: books were based at the shelf slab's *base* instead of its *top* — they intersected the wood by exactly the slab thickness. In the rebuilt bookcase every book sits ON the shelf (base = slab height + 0.1), on a case that's now **2 tiles wide** with side panels, a roof, and ghost slots on the lower shelf for volumes not yet made. 🎬
- **Readable spines.** Each book grew (~1.0 unit tall, spine out) and carries its **title vertically on the spine** — real SVG text, rotated −90°, squeezed to the book height with textLength, ink color chosen by the volume color's lightness. Zoom in: "Moon diary", "비 오는 날", right there on the shelf. 🎬🎬
- **The footprint system**: furniture can span tiles now — occupancy, walkability, placement rules (no overlaps, no half-on-loft, not on the ladder, not under her feet) and removal all footprint-aware. Bookcases and the new **trophy shelf** are 1×2; the trophy shelf displays your **last three completed boards** as framed cards, tilting alternately, growing as you archive.
- **She can rest now.** Two new inhabitables: a **sofa (1×2)** — click it, she walks over and *sits*, legs dangling, hands on the cushions, smiling at the camera — and a **bed (2×2)** with headboard, pillow, and blanket — click it and she *lies down, tucked in, eyes to the ceiling, still smiling*. Tap anywhere to stand back up (she dismounts to where she boarded). Toasts: "앉았어요 — 잠깐 쉬어요" / "누웠어요 — 오늘도 수고했어요". 🎬🎬🎬 (the lying-down shot is the most affectionate frame in the app)
- **Game-level layout**: four zones across the 21×21 — living (sofa + table + radio + lamp), library (two big bookcases + trophy shelf + bookstack), **a bedroom corner** (bed + rug + lamp + plant), the loft — plus scatter (plants, cushions, a second bookstack). New deco kind: 책더미 bookstack.
- **Every sheet breathes**: the `.ov` overlay system now fades (280ms) with the sheet rising (340ms) — capture, creator, minting, everything — and the **recap sheet staggers**: player rises at +60ms, buttons at +160ms, per the same curve as the volume fan.
- Safety details: removing furniture she's sitting/lying on stands her up first; sit/lie state anchors the camera and speech bubbles to the seat.
- Testing note: one test-harness bug (my slice cut at the first *nested* `</g>` so trophy cards always counted 1 — the app was right, again). App-side: zero new bugs; the overlap fix and pose system passed first run.

## 2026-07-23 · v0.13 — the books get their colors back (`versions/kept_v0.13_oklch_fan.html`)

- **BUG #8 — every book was black (found by Jaywon).** 🎬🎬🎬 The best bug of the series. `shade()` — the function that darkens voxel faces — only knew how to parse **hex** colors. But volume colors (and catalog colors) are **OKLCH** strings. So `parseInt('klch(0.66…', 16)` → `NaN` → `rgb(NaN,NaN,NaN)` → an *invalid paint* → and SVG's spec-mandated fallback for invalid fill is **black**. Every book, silently black. And the hidden twist: **the trophy stand's 9 board chips had been black the whole time too** — same code path, nobody noticed because we never looked closely. Fix: `shade()` now speaks OKLCH natively — it scales the L channel (clamped .05–.985), which is *perceptually correct* shading, better than the RGB multiply the hex path does. The bug's fix improved the system. On-camera: "검은 책의 범인은 NaN이었다" — show `rgb(NaN,NaN,NaN)` in devtools, then the reload where all four volumes bloom into their colors and the trophy chips light up.
- **The fan opens like a held breath now.** The volume overlay was `display:none → flex` — an instant pop right after the lovely book-pull. Now: the backdrop fades in over 320ms and the three cards **rise and settle in a stagger** (70ms apart, same no-bounce curve as everything else). Close still slides the book back. The full ritual: click spine → she hops over → book slides out → breath → cards rise. 🎬 (re-film the library one-take — it's complete now)
- Verified: oklch dark faces compute exactly (L 0.66 × 0.68 = 0.449), highlights clamp at 0.985, zero NaN in the scene, 8 books / 4 distinct colors, trophy chips colored, hex path untouched.

## 2026-07-23 · v0.12 — she hops, books pull out (`versions/kept_v0.12_bookpull_hop.html`)

- **The warp is gone.** Movement was discrete re-renders — she teleported tile to tile (Jaywon: "looks like it's warping"). Now every step is a rAF tween: fractional position between cells + a **parabolic hop arc** (`sin(t·π)·0.22`), legs in mid-air pose during the hop, clean landing on the exact tile. Climbs interpolate height smoothly up the ladder instead of jumping 0→2. The camera follows her fractional position, so the drift is continuous too. TEACH: the whole gait is three numbers — hop height .22, step 170ms, climb 260ms. 🎬🎬 (film the same far-corner walk as v0.11's reel — before/after of warp vs hop)
- **Books are individuals now.** Each bookcase shelves 4 volumes as separate voxel books, **spines out** (with a lighter spine-stripe detail), each its own click target. Click a book → she walks to the shelf → **the book physically slides out of the case** (420ms, slight downward tip) → *then* the volume slideshow opens, already on that book. Close the overlay → **the book slides back in**. The full library ritual. 🎬🎬🎬 (one take, zoomed in: click the third book, watch her walk, watch it pull, the fan opens — say nothing until the book slides back)
- Interaction subtlety: clicking the *case* still works (defaults to book 0), and in 배치 mode clicking any book correctly picks up the whole bookcase (delegation checks edit-mode first, then books, then acts).
- `shade()` gained highlight clamping (f>1 now saturates at 255 instead of overflowing into broken rgb values) — needed for the spine stripes.
- Headless-verified with a fake-rAF harness pumping deterministic frames: 8 clickable spines, airborne mid-step (hop>0.05 at t≈0.5), exact landings, the walk→pull→open chain resolving to the right volume, slide-back on close. Visual pass still owed.

## 2026-07-23 · v0.11 — a big cozy world (`versions/kept_v0.11_big_world.html`)

- **21×21.** The room grew from 49 tiles to 441 — big enough to *live* in, per Jaywon's "people love a big cozy personal space." Three seeded zones: the living center (rug, table, radio, lamp), a reading corner by the far wall (two bookcases, trophy stand, cushion), and the loft corner (platform + ladder + moon lamp). The window and the wall-frame moved to hang above their zones.
- **The camera follows her.** A lerped follow-cam (`CAM += (target-CAM)*0.1` — the TEACH comment calls it "camera laziness") pans the viewBox as she walks; ➖/➕ zoom from 50% to 180%. The world renders whole; the camera decides what you see. 🎬🎬 (film: tap the far corner and let the camera drift after her across the whole room — say nothing)
- **The minimi got a body.** ~30 voxels now: separate shoes, two-segment legs, **pants-or-skirt bottoms**, hip/torso/shoulder stacking, swinging arms with skin-tone hands, neck, and a **smile**. New creator rows: 하의 (바지/치마 + 4 colors), 신발 (3), 포니테일 hair, 귀걸이, pink hair color. She can finally look like *someone* — like you. 🎬🎬
- **Responsive fix caught by arithmetic**: the scene was CSS-fixed at 580px but the phone is ~360 — switched to fluid width + `preserveAspectRatio: slice`, and `worldToCss` now measures the real rendered box so hearts and speech bubbles land on her at any zoom on any screen.
- Verified headless: 441-tile scene, long BFS routes, the relocated ladder path (10,12)→(13,6)→loft, camera convergence + viewBox writing, zoom clamps, skirt≠pants rendering, no eyes from behind, creator rows. **Visual pass still owed to Jaywon's eyes.**

## 2026-07-23 · v0.10 — the voxel 미니룸 + catalog layers (`versions/kept_v0.10_voxel_room.html`)

- **BUG #7 — furniture floating over the UI (found by Jaywon).** 🎬🎬 In v0.9, opening 꾸미기 left some furniture drawn ON TOP of the sheet. Cause: my depth trick set `z-index = y` on furniture (values up to ~310) while overlays sit at z 80–90 — the room's children were competing in the *app's* stacking context. Two-part fix: `isolation: isolate` on the room container (its own stacking universe), and better — the rebuild renders the entire room as **one SVG with painter's-algorithm sorting**, where z-index doesn't exist at all. On-camera line: "한 장의 그림 안에서는 z-index 전쟁이 없다."
- **The room is voxel now** — the 싸이월드/아이러브커피/CoC viewpoint Jaywon specced: 2:1 dimetric 7×7 grid, every object built from three-face voxel cubes, tile-hop walking via BFS pathfinding (she routes *around* the table), four facings with eyes only toward the camera (walking away shows the back of her hair). 🎬🎬
- **Heights + the ladder.** A loft platform stands at height 2; tap it and she walks to the ladder, climbs, and arrives upstairs — the async test literally proves the path: (4,5) → around furniture → ladder base (6,2) → level 2 → (6,0). The moon lamp lives up there. 🎬🎬🎬 (film the climb in silence)
- **Everything is furniture now, including the shelves**: bookcases (3 woods — and the books on them ARE your volumes, tap to open), trophy stands whose top face renders your latest completed board in 9 voxel chips, rug/plant/lamp/table/cushion/radio/moon-lamp. Edit mode: tray with voxel thumbnails, tap floor to place (with rules: not on the ladder, not on occupied cells, not under her feet), tap furniture to pick up.
- **Affection pass**: the window shows tonight's moon and stars · **your latest keep hangs framed on the wall and updates as you keep** · the lamp toggles warm light pools · tap her → a heart floats up and she speaks ("오늘 뭘 담아볼까?") · the radio still plays synthesized rain. The room remembers you now.
- **Voxel minimi creator**: same 꾸미기 sheet, now driving voxel layers — 4 skins × 4 hair styles × 4 hair colors × 5 tops (earned/event labels intact) × glasses/cap.
- **Catalog layers (Jaywon's structural catch)**: the catalog tab now leads with **나만의 순간 (solo)** → **서클의 순간** → **공식 도감** — the self-diary and setlog layers are finally *visible*, not buried. Per-entry promotion: 서클로 올리기 (instant), 공개 제안하기 (enters clustering→vote, shows 공개 심사 중), never demoted. Two seeded customs demo it on load: 엄마의 김치전 (solo), 새벽 라면 산책 (circle).
- All headless: projection math, walkability, BFS-around-furniture, ladder-to-loft async walk, 49-tile scene integrity, facing-aware eyes, place/remove rules, thumbnails, section ordering, promotion chain, scoped minting, retro-mint compatibility. **Visual pass pending Jaywon's return** — logged honestly: nobody has *seen* this room yet; the tests say it stands, the eyes will say if it charms.

## 2026-07-23 · v0.9 — the room becomes a place (`versions/kept_v0.9_room25d.html`)

- **Ground-plane movement**: tap anywhere on the floor and she walks there — x *and* depth. She shrinks toward the back wall (0.72×) and grows toward the front (1.17×), passing behind and in front of furniture via depth stacking. The entire "2.5D" trick is three lines, marked TEACH in the source: feet-anchored translate, scale-by-depth, `z-index = y`. 🎬🎬 (film: tap far corner → she walks *into* the room getting smaller; tap front → she walks at the camera)
- **The character creator (꾸미기)**: layered SVG generator — 4 skin tones × 4 hair styles (숏컷/단발/긴머리/번헤어) × 4 hair colors × 5 tops × accessories (안경/캡모자). Live preview, and the earned/event outfits carry their labels ("가을 코트 🍂 earned — Autumn board"). This is the "nobody will think of it as themselves" fix: identification through choices. 🎬🎬 (film a full makeover, then walk her around as *you*)
- **Furniture placement (배치)**: edit mode opens a tray — rug, plant, floor lamp, cushion, low table — tap the floor to place at that exact spot with correct depth scale, tap furniture to pick it up. Rugs always render under everything; she walks behind the plant and in front of the cushion. The room economy now has its canvas. 🎬
- **Design note worth teaching (not a bug — designed around it preemptively)**: three transforms had to coexist — position, depth scale, breathe/flip — and CSS transforms on one element clobber each other. Solution: three nested layers, one transform each (`.minimi` position / `.mscale` depth / `svg` breathe+flip). "레이어 하나에 변형 하나" is the on-camera rule of thumb.
- Engine passed headless tests first try: clamped walks, distinct hair layers, furniture z-order, creator state. 3D formally deferred per decision — this is the 2.5D bet, and it already feels inhabited.

## 2026-07-23 · v0.8 — unnumbered moments (`versions/kept_v0.8_unnumbered.html`)

- **The shower-thought feature, working end-to-end.** Catalog → "＋ 나만의 순간 만들기": pick a family, name the moment, live "did you mean" suggestions appear as you type — and **"mint anyway" is never blocked** (locked decision: suggestions advise, publicization is the only gated step). The custom card renders with a **blank number slot — №___** — in a family-generated color, fully keepable, circle-only, never on public walls or official boards. 🎬🎬
- **The retro-mint payoff**: on a custom entry, "demo: 213 others minted something like this" → the notification — *"№601. Your moment became official. You were keeping it before it had a name."* — founding-keeper mark, and every past keep on the timeline **inherits the number instantly** (___ → 601 everywhere: catalog, cards, recap, story-card export). 🎬🎬🎬 (this is the single most filmable moment in the app so far)
- **Moments-first restructure** (locked): entry pages now lead with the wall ("The wall · 268 moments") directly under the hero; your keeps follow; catalog rows count "moments." Boards keep their tab per decision — quick access drives participation.
- **BUG #5 — the app failed the founder's own example.** 🎬🎬 The did-you-mean scored "listening to my favorite song on repeat" vs №101 "When the song matches the moment" at 0.25 — below threshold — because only one meaningful word overlaps and stopwords ("the", "when") polluted the denominator. Fix: stopword filter + shorter-side denominator, so one strong shared word ("song") is enough to surface a suggestion. On-camera beat: the exact sentence from the product discussion, failing, then found. Also the honest lesson: this is why the real app uses embeddings, not word matching.
- **BUG #6 — hangul broke my Latin assumptions.** 🎬 The suggestion box required 3+ characters before searching — reasonable for English, silently dead for Korean, where 첫눈 is a complete word in 2 syllables. Fix: hangul-aware minimum length. One-liner on camera: "한국어는 두 글자면 단어다."
- Spec updated (`kept_concept.md`): unnumbered moments §2, seven-layer moderation locked as MUST-IMPLEMENT §12, moments-first §3, 2.5D minimi direction §6. **v0.9 queued**: isometric room, layered character creator, furniture placement.

## 2026-07-23 (overnight) · v0.7 — the first minute (`versions/kept_v0.7_onboarding.html`)

- **Do-first onboarding**: the app now opens onto one full-screen question — "오늘 뭘 savor 했나요?" — five easy numbers, one tap → straight into the capture flow → your first stamp → back on Today with a single dismissible overview card ("there are also boards, circles, and your room — ⓘ Field Guide"). The walkthrough IS the first keep; ~40 seconds start to stamp. Per the locked decision: **nothing is time-gated** — the fine print on the onboarding screen says so explicitly. 🎬🎬 (film the whole first minute in one unbroken take — that's the reel)
- **"Just looking" path** respected: skip → full app, Field Guide as the map.
- **Illustrated empty states begin**: search for a moment that doesn't exist → a hand-drawn pencil-doodle card ("그 № 는 아직 없어요 — maybe it's waiting to be minted"). The doodle is deliberately wobbly SVG — the "a human drew this" signal. More of these are exactly the kind of UI work reserved for Jaywon's sharpening pass. 🎬
- **Field Guide completed**: recaps/story cards, minting, and a live 48-swatch strip of the generated palette (6 per family) now included — the in-app map for evaluators, per the "people need features to evaluate" decision.
- Cleanup: removed the old inline first-run card (superseded by the overlay) and its dead CSS.
- No new bugs this round; the onboarding flow logic passed headless tests first try (pick → aimed capture → keep → overview routing).

## 2026-07-23 (overnight) · v0.6 — event night (`versions/kept_v0.6_event_night.html`)

- **Event-night mode**, demoable on command: tap "▶ demo: make tonight the full moon" on Today. The moon nudge goes live (pulsing dot), the invitation swaps to №600 with a **keeper counter that ticks upward in real time** (+1–3 every ~1.7s) — the "3,241 people are looking at the same moon right now" feeling, on screen. 🎬🎬 (film the counter climbing; don't narrate over it, let it tick)
- **Dated stamps**: keeping №600 during the event stamps the capture — "🌕 Full Moon · Jul 23 2026 · you are keeper №3,242" — in the result card AND permanently on the timeline card. Your keeper number is the moment's serial number. 🎬
- **The keeper certificate is a real PNG**: cream paper, double-rule border, the artwork in a print frame, the entry in both languages, a color bar in the entry's own color, "Keeper №3,242 · of 3,251 who looked up tonight", the kept. wordmark. Downloads on tap from the capture result. This is personalized-gift #1 from the global-board spec, working. 🎬🎬 (save it, open it full-screen, say nothing for 2 seconds)
- **The minting vote sheet**: three community-suggested entries with live vote bars — tap to vote, one vote per keeper (second tap politely refuses), "winner mints as №601 when the board completes." The community-grows-the-catalog loop, tangible. 🎬
- Testing note (honest): the first two test-harness runs failed on *stub* gaps (my fake DOM lacked `.remove()`, my section-splicer cut a comment in half) — the app code itself passed every assertion first try. Logged because "the test harness is also code and also has bugs" is a relatable beat.

## 2026-07-23 (overnight) · v0.5 — she walks, the radio plays (`versions/kept_v0.5_minimi_room.html`)

- **The minimi walks now** — tap the floor and she strolls there with swinging legs, the camera panning to follow. The one-line secret worth teaching on camera: `transform-box: fill-box` — without it, SVG legs rotate around the *canvas* origin and she becomes a windmill. That windmill state is 3 seconds of great footage: remove the property, reload, horror, restore. 🎬🎬
- **She walks to the shelf.** Tapping a volume no longer just opens it — she walks over first, *then* the volume comes down. One `walkTo(x, callback)` and the room feels inhabited instead of furnished. 🎬 (film the before: overlay pops instantly / after: she walks, then it opens)
- **Outfits**: tap the outfit chip — 여름 셔츠 → 가을 코트 🍂 (earned — Autumn board) → 달 파카 🌕 (event keepers only). The earned/event labels ARE the cosmetic economy, visible. 🎬
- **The radio actually plays.** No audio files — synthesized live with WebAudio: rain = white noise through a 900Hz lowpass; waves = 420Hz lowpass with a 0.11Hz swell LFO; night air = faint bandpass hiss + cricket chirps. 🎬🎬 ("라디오에서 나오는 빗소리, 사실 파일이 아니라 수학입니다" — filtered noise IS rain)
- **BUG #4 — metronome crickets.** First night-air version used `setInterval` with one fixed random delay: every cricket chirped in perfect rhythm, deeply uncanny. Fix: recursive `setTimeout` drawing a fresh 450–1350ms gap per chirp. Tiny fix, perfect on-camera beat about why "random once" isn't random. 🎬
- Trophy pipeline from v0.4 confirmed: complete a board → deal next → the ledge grows (up to 2 shown + "+N" counter).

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
