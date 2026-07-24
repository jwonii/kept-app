# What to include on reels — per-version shot checklists

*Companion to BUILDLOG.md (the stories) and reels_plan.md (the strategy). Each section = exactly what to screen-record when replaying that version on camera. Load the version file, record the listed beats, done.*

---

## REPLAY MATRIX — what's frozen where (verified 2026-07-23)

**All 17 versions (v0.0–v0.16) exist twice**: as openable files in `versions/` and as git tags on github.com/jwonii/kept-app. Every file runs standalone — double-click, it works.

**Bugs preserved ALIVE in snapshots** (open the file, the bug is happening — no re-breaking needed):
- **BUG #8 black books** → open `kept_v0.12_bookpull_hop.html`: the shelf is black *right now*. Then open v0.13: colors. Hard cut = the reel.
- **Warp movement** → `kept_v0.10`/`v0.11`: she teleports tile-to-tile. v0.12: she hops. Split-screen ready.
- **BUG #7 furniture over UI** → `kept_v0.9_room25d.html`: open 꾸미기 with furniture in frame — it floats over the sheet, live.
- **The whole AI-UI-vs-human arc** → v0.0 (dark AI chrome) vs any current version.

**Bugs needing a paste-back** (exact broken code preserved in BUILDLOG.md entries): #1 one-dot universe (broken rng), #2 escaping art (svg sizing), #5 similarity threshold, #6 hangul min-length. Each BUILDLOG entry has the before-value to re-insert on camera.

**Code-tour waypoints**: 14 `TEACH:` comments in the current build (`grep -n "TEACH" kept_mockup.html` lists them) — each is a filmable knob: tilt, grain, gait numbers, camera laziness, hop height, the projection one-liner, isolation:isolate. That's your "going through the code" script: jump TEACH to TEACH.

**The skill install is re-runnable for real** — no pretending needed: `/plugin uninstall ui-ux-pro-max@ui-ux-pro-max-skill`, film the reinstall (`/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` → `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`), then run the two caged queries on camera — they're deterministic and produce the same outputs:
```
python3 "$HOME/.claude/plugins/cache/ui-ux-pro-max-skill/ui-ux-pro-max/2.11.0/.claude/skills/ui-ux-pro-max/scripts/search.py" "entrance stagger reveal micro-interaction feedback" --domain ux -n 5
python3 "$HOME/.claude/plugins/cache/ui-ux-pro-max-skill/ui-ux-pro-max/2.11.0/.claude/skills/ui-ux-pro-max/scripts/search.py" "stagger reveal counter tick" --domain gsap -n 3
```
Before/after for that reel: v0.15 (no pressed states — press a chip, nothing) vs v0.16 (everything compresses).

---

## v0.0 — the AI first draft (`versions/kept_v0.0.html`)
**Reel:** 제작기 №002 "AI 페어한테 첫 드래프트를 시켰다"
- [ ] Cold open: load the file, scroll Today → Catalog → tap №600 → wall
- [ ] The capture flow end-to-end (sample pick → note → share toggle → stamped card)
- [ ] The recap player playing (this was already working in v0.0 — flex it)
- [ ] **The critique beat (the important one):** point at the dark chrome, uniform rounded cards, pill soup — "이게 AI가 만든 UI의 냄새다" — sets up the whole humanization series
- [ ] The Savor+ paywall sheet — then explain why we killed tiers entirely (good storytelling beat: the product got *more* generous as it got more real)

## v0.0 — the two banked bugs (replayable debugging reels)
**Reel: "one-dot universe."** Paste the broken rng back into v0.0 (BUILDLOG has it): every moon/star/raindrop stacks on one point → art is a single floating dot. One-sentence cause on camera: "내 랜덤이 랜덤이 아니었다" — `(s*233280+9301)%233280` is constant. Fix → reload → every card blooms at once. Before/after is 3 seconds of pure payoff.
**Reel: "art escaping its frame."** Remove the svg sizing rules → night skies overflow, color bands print over photos. Fix → everything snaps into place.

## v0.1 — the 300-color system (`versions/kept_v0.1_colors.html`)
**Reel:** "300가지 색을 하나도 안 고르고 만들었다"
- [ ] Open → the bloom (304 swatches stagger in). Hit **Replay the bloom** as many times as takes need
- [ ] Click 3–4 swatches → the proof card stamps up with EN/KR text, readable on every color
- [ ] Toggle **Paper / Night** — cards identical, chrome flips
- [ ] Zoom the footer formula: hue neighborhood ± lightness band = harmony without hand-picking
- [ ] TEACH beat: change one family hue in the source (±20°), reload, whole category changes mood

## v0.2 — the paper rebuild (`kept_mockup.html` at tag v0.2)
**Reel:** "AI가 만든 UI vs 내가 고친 UI — 1편"
- [ ] Split screen or hard cut: v0.0 dark chrome ↔ v0.2 paper. Same app, different soul
- [ ] The half-degree tilt TEACH beat: set `--tilt: 0deg` live → "갑자기 AI 냄새 나죠?" → back to 0.5deg
- [ ] Paper grain slider: `--grain: 0` (laminated) → `0.1` (newsprint)
- [ ] Catalog scroll: rarity glyphs ● ❄ ◆ ★, KR sublines, "possible this evening — rain" feasibility hint
- [ ] Capture with 나만/서클/모두 audience picker + film presets changing the preview live
- [ ] Boards tab tour: wild slot, completed board stamp, **Deal the next board** ritual
- [ ] Room: pull a volume off the shelf, tap the radio, tap the floor → minimi walks
- [ ] Field Guide sheet (ⓘ on Today)

## v0.4 — live boards (`versions/kept_v0.4_boards_live.html`)
**Reel:** "빙고판이 진짜로 돌아간다"
- [ ] Boards tab: point out 6/9 filled, the two hot cells ("possible today")
- [ ] Tap №386 empty cell → capture opens *already aimed at №386* → keep it → cell fills with your photo
- [ ] Fill №233 → **watch the lucky board across the screen also fill** (one keep, two boards) + the 1-line prize toast
- [ ] Fill №77 → completion stamp slams on (say nothing, let it land) → pause → **Deal the next board**
- [ ] Cut to Room: the completed board is now a trophy on the ledge
- [ ] Reroll demo: arm reroll, swap a cell, "one per board, never buyable"
- [ ] Keep №590 (rare) → wild slot fills ★
- [ ] **The test-failure story from BUILDLOG (BUG #3)** — best debugging beat so far: the failing assertion on screen, then the realization the app was right

## v0.5 — she walks, the radio plays (`versions/kept_v0.5_minimi_room.html`)
**Reel:** "방에 사람이 살기 시작했다"
- [ ] Tap the far side of the floor → she walks, legs swinging, camera pans
- [ ] **The windmill bug beat**: delete `transform-box:fill-box` in devtools → legs helicopter → restore. Say "SVG의 회전축은 기본이 캔버스 원점" — best 3-second horror/relief cut of the series
- [ ] Tap a volume spine → she walks to the shelf FIRST, then it opens (film v0.4's instant-pop as the "before")
- [ ] Outfit chip ×3: summer shirt → autumn coat (earned) → moon parka (event) — read the labels out loud, that's the monetization story in one screen
- [ ] Radio ×4 with sound ON: off → 빗소리 → 파도 → 밤공기. Hold on 밤공기 for the crickets
- [ ] **Metronome-crickets bug (BUG #4)**: play the setInterval version (BUILDLOG has it) — perfectly rhythmic chirps, uncanny — then the fixed version. "랜덤을 한 번만 뽑으면 랜덤이 아니다"
- [ ] Close: "빗소리는 파일이 아니라 수학" — show the 6 lines of WebAudio

## v0.6 — event night (`versions/kept_v0.6_event_night.html`)
**Reel:** "오늘 밤, 3,241명이 같은 달을 봤다"
- [ ] Today → tap the demo toggle → the app *changes state*: live dot, event card, counter ticking
- [ ] Hold on the keeper counter for 4–5 seconds of silence — the number climbing IS the pitch
- [ ] Keep №600 → the stamp: "you are keeper №3,242" (read it out loud once)
- [ ] **Save keeper certificate → open the PNG full screen.** Two seconds of silence again
- [ ] Timeline: show the gold event stamp is permanent on the card
- [ ] Boards → 미리보기 minting vote → vote → try voting twice (the polite refusal is charming)
- [ ] Closing line: "동시성은 외로움의 반대말" / "everyone's moon, your serial number"

## v0.17 — sound & place (`versions/kept_v0.17_sound_place.html`)
**Reel:** "목업에서 소리가 난다" — FILM WITH SOUND ON
- [ ] Capture flow: pick 빗소리 → keep → open the recap → press play → **the rain starts with the first card**. Hold.
- [ ] Tap the Apple Music chip → the licensing toast → one-line explainer: "인스타는 레이블에 돈을 낸다. 우리는 구조로 푼다" (3 lanes graphic)
- [ ] 📍 toggle with the privacy line in frame ("동네까지만") → keep → timeline shows 📍성수동 → the gold "성수동 keeper ×2" badge
- [ ] Story card PNG with the 📍 place printed on it — open full screen
- [ ] Moral card: 저작권과 프라이버시는 나중에 붙이는 게 아니라 처음부터 설계

## v0.16 — game-feel Today (`versions/kept_v0.16_gamefeel_today.html`)
**Reel:** "AI 스킬을 우리 안에 가뒀다" (the caged-tool story)
- [ ] Open Today: the day rises section by section (film the cold open twice — once normal, once 0.5x)
- [ ] ↻ 다시 뽑기 ×3: new invitations dealing in, colors changing
- [ ] Event night on → the counter POPS with every tick
- [ ] Press-and-hold any button: the .97 compress — "설치한 스킬의 첫 지적: 눌림 피드백이 없다"
- [ ] The caged-tool TEACH beat: show the skill's 84-styles menu → "우리는 안 씀" → show the two --domain queries we DID run → the numbers it corrected (26px → 10px)
- [ ] Moral: 도구는 시스템 안에서만 — the skill serves the design language, never replaces it

## v0.15 — game-feel boards (`versions/kept_v0.15_gamefeel_boards.html`)
**Reel:** "빙고판에 손맛이 생겼다"
- [ ] Cold-open the Boards tab: cells deal in card by card (film at 0.5x for the drop)
- [ ] Keep №386 from the board → the stamp + gold ring in the cell
- [ ] Keep №58 → the lucky line SWEEPS 1-2-3 — replay this 3 times in the edit
- [ ] Fill the last circle cell → the Complete stamp SLAMS, board settles → hold silence → deal next → new board deals in
- [ ] Wild slot breathing gold in the corner of frame the whole time (never point at it — let commenters find it)
- [ ] TEACH beat: "이펙트는 전부 원샷 플래그 6개 + keyframes 15줄" — juice is cheap, restraint is the design

## v0.14 — room betterment (`versions/kept_v0.14_room_betterment.html`)
**Reel:** "이제 집이라고 불러도 될 것 같다"
- [ ] Zoom-out tour of the four zones: living → library → bedroom → loft (one slow camera drift)
- [ ] Library close-up: the big case, spines with READABLE titles — read one out loud ("비 오는 날…")
- [ ] Pull a book from the big shelf (the ritual, now with titles)
- [ ] Trophy shelf: three framed boards tilting — "완성한 보드는 여기 걸린다"
- [ ] **Sofa**: click → she walks → sits, legs dangling → hold 3 seconds of her just sitting there
- [ ] **Bed**: click → she lies down, tucked in, eyes up, smiling → the toast "오늘도 수고했어요" → END CARD on this frame
- [ ] 배치 mode with big furniture: try to place the bed overlapping the sofa (politely refuses), place it somewhere new
- [ ] Recap open: sheet fades, player rises, buttons follow — point at the stagger ("모든 시트가 숨을 쉰다")

## v0.13 — the black books (`versions/kept_v0.13_oklch_fan.html`)
**Reel:** "검은 책의 범인" — the best debugging story of the series
- [ ] Open v0.12: all books black. Zoom in slowly. "왜 다 검은색이지?"
- [ ] Devtools on a book polygon: fill="rgb(NaN,NaN,NaN)" — freeze frame on the NaN
- [ ] One-line explanation: shade()는 hex만 알았고, 팔레트는 OKLCH로 말한다
- [ ] The twist: pan to the trophy stand — "얘도 처음부터 까맸다" (nobody noticed)
- [ ] Reload on v0.13: four volume colors bloom, trophy chips light up
- [ ] The moral (hold card): 버그 고치다 시스템이 좋아졌다 — L-channel shading is perceptually correct
- [ ] Bonus: re-film the complete library ritual — spine → hop → pull → breath → cards rise in stagger

## v0.12 — she hops, books pull out (`versions/kept_v0.12_bookpull_hop.html`)
**Reel:** "책을 진짜로 꺼낸다"
- [ ] Before/after: v0.11's warp-walk vs v0.12's hop (same far-corner route, split screen)
- [ ] Zoom in on a hop: the arc, the mid-air leg pose, the landing
- [ ] **The library ritual in one take**: click the 3rd book → she walks over → the book slides out and tips → the volume fan opens on Moon diary → close → the book slides back in. Silence throughout, then: "이게 앱이에요"
- [ ] Ladder climb — now smooth, height interpolates rung by rung
- [ ] TEACH beat: gait = three numbers (hop .22 / step 170ms / climb 260ms); crank hop to .6 for the kangaroo take (comedy beat)

## v0.11 — a big cozy world (`versions/kept_v0.11_big_world.html`)
**Reel:** "방이 세상이 됐다" (pairs with the v0.10 reel or replaces it)
- [ ] Zoom out to 50% — the whole 21×21 world in one frame, three zones visible
- [ ] Zoom to 180% on her face — the smile, the earring
- [ ] Tap the far corner: the camera drifts after her across the room. NO narration, let it breathe
- [ ] 꾸미기 full makeover v2: skirt + pony + pink hair + earring — "드디어 나 같다"
- [ ] The reading corner: walk her there, open a bookcase, the wall frame with your last keep is right beside it
- [ ] Ladder climb to the moon lamp, zoomed in
- [ ] TEACH beat: change camera laziness 0.1 → 0.03 ("꿈꾸는 카메라") → 1 ("경호원 카메라")

## v0.10 — the voxel 미니룸 (`versions/kept_v0.10_voxel_room.html`)
**Reel:** "내 방이 생겼다" (this is the flagship room reel — film v0.9 as the "before")
- [ ] Cold open: v0.9's flat room → hard cut → the voxel room. Same app, one night apart
- [ ] Tap the far tile: she hops tile-by-tile AROUND the table (point at the pathfinding)
- [ ] **The ladder**: tap the loft → she walks, climbs, arrives upstairs by the moon lamp. Silence, then "사다리도 타요"
- [ ] Tap her → heart + "오늘 뭘 담아볼까?" speech bubble
- [ ] Tap the wall frame: "마지막으로 담은 순간이 벽에 걸려요" — keep something new, come back, the frame changed
- [ ] 배치 mode: pick up the bookcase → the books go with it (they're your volumes) → place it somewhere new
- [ ] Trophy stand close-up: the top face is literally your last completed board in 9 voxel chips
- [ ] BUG #7 beat: v0.9 furniture floating over the 꾸미기 sheet (Jaywon found it) → the isolation/one-SVG fix → "한 장의 그림 안에서는 z-index 전쟁이 없다"
- [ ] Catalog reel (separate short): the three sections scrolling — 나만 → 서클 → 공식 도감 → promote 김치전 to the circle → 공개 제안 → "공개 심사 중"

## v0.9 — the room becomes a place (`versions/kept_v0.9_room25d.html`)
**Reel:** "미니미가 드디어 나를 닮았다"
- [ ] Cold open on the old 1D walk (v0.5 file) → cut to v0.9: tap the BACK corner — she walks into the room, shrinking. Tap front — she walks at the camera
- [ ] 꾸미기 full makeover on camera: skin → 번헤어 → 안경 → 달 파카 (read the "event — moon keepers" label aloud)
- [ ] Walk the customized her past the plant (behind) and the cushion (in front) — point at the occlusion
- [ ] 배치 mode: place a lamp deep in the room (small), same lamp up front (big) — depth in one shot
- [ ] Pick everything up, redecorate to taste, exit edit mode — "방 꾸미기의 반은 다시 꾸미기"
- [ ] TEACH beat: show the three lines (translate anchor / scale-by-depth / z-index:y) — "2.5D는 사실 세 줄"
- [ ] Layer rule beat: "레이어 하나에 변형 하나" with the three nested divs on screen

## v0.8 — unnumbered moments (`versions/kept_v0.8_unnumbered.html`)
**Reel:** "당신의 순간이 번호를 얻기 전에"
- [ ] Catalog → ＋ 만들기 → type "listening to my favorite song on repeat" slowly → №101 surfaces as did-you-mean → say "비슷하지만, 내 건 달라" → **mint anyway**
- [ ] The №___ card appears — hold on the blank slot ("번호를 기다리는 중")
- [ ] Keep it → the stamp reads "№___ joins your index"
- [ ] **THE moment**: tap the retro-mint demo → "№601. You were keeping it before it had a name." → founding keeper chip → cut to timeline: every old card now says 601. Film this in one take, no narration until after
- [ ] BUG #5 beat: show the failing test on the founder's own sentence, then the fix ("단어 하나 겹치면 충분해야 한다")
- [ ] BUG #6 beat: type 첫눈 → nothing (old build) → fix → suggestion appears ("한국어는 두 글자면 단어다")
- [ ] Close on the privacy line: the app learns the *names*, never the photos

## v0.7 — the first minute (`versions/kept_v0.7_onboarding.html`)
**Reel:** "온보딩이 곧 첫 기록"
- [ ] ONE UNBROKEN TAKE, stopwatch overlay optional: open app → "오늘 뭘 savor 했나요?" → tap №128 → sample → note → 담기 → stamp → overview card. Under a minute
- [ ] Point at the fine print: "everything unlocked from day one — nothing is time-gated" (this was a real design argument; tell it)
- [ ] Search "zzz" → the wobbly pencil doodle empty state ("그 № 는 아직 없어요")
- [ ] Field Guide: scroll the full map + the 48-swatch strip
- [ ] Callback line: "튜토리얼을 스킵하고 싶게 만들지 말고, 튜토리얼이 곧 앱이게 하라"

## v0.3 — recap + real story cards (`versions/kept_v0.3_recap.html`)
**Reel:** "목업이 진짜 PNG를 뱉는다"
- [ ] Room → "Your July, kept" → recap plays (card ↔ photo beats, progress segments)
- [ ] Keep a new moment, reopen recap → **it re-edited itself** (say this out loud, it's the hook)
- [ ] **Save story card · PNG** → real file downloads → open it at full size, show the print frame, the wrapped title, your note, the `kept.` wordmark
- [ ] One-liner for devs in comments: "SVG → canvas → PNG, and in the iOS app this exact pipeline becomes AVFoundation"
