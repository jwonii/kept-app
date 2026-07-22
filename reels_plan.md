# Kept — Reels Plan (제작기 시리즈)

*The founder-led content strategy, locked 2026-07-23. Pull this up anytime.*

---

## Principles

1. **The numbered devlog.** Every reel is a numbered entry — **제작기 №001, №002…** — with title cards in the app's own card aesthetic (bold black type on a flat color). The devlog *is* the first collection; viewers learn the design language before install.
2. **The hook vs the story.** "서울대생이" earns the first 1.5 seconds; "자기가 쓰고 싶어서 만든" earns the follow. SNU in hooks/subtitles for the first wave, then let the "만드는 사람" persona take over. Expect and ignore 학벌팔이 salt; self-awareness > defensiveness.
3. **Cadence: 1/week, same anchor day.** Burst to 2–3/week only in the 2 weeks pre-launch. Never daily — a dead account after six daily posts is worse than a steady weekly one.
4. **The devlog follows the build, never the reverse.** Don't build showy things for content. Film scraps continuously (30s of screen recording at the end of each work session), edit in one weekly 1–2h block. ≤2h production per reel.
5. **Reel anatomy**: hook (1.5s headline) → 15–25s of one transformation or one delight → payoff or audience question.
6. **Language**: Korean-first, English subtitles burned in. Proper EN versions only for proven performers.
7. **The honesty line**: reenacting true events on a compressed timeline = fine (the idea did hit, the build did happen). **Real bugs over staged bugs, always** — we have documented ones in BUILDLOG.md. Undisclosed advertising / astroturfing = never (뒷광고 rule).
8. **AI disclosure: proactive, framed as content.** "1인 개발, AI와 함께" — taste and decisions are Jaywon's, AI is the power tool. The "AI가 만든 UI vs 내가 고친 UI" series is the standing proof of human craft. Never make the AI the protagonist. Being found out later is the scandal; being open from reel one is a non-story.
9. **No public deadlines.** Announce "when it's beautiful," not dates. Open App Store pre-order 2–4 weeks out so viral spikes convert instead of evaporating.
10. **Versioning is the time machine.** Every milestone lives as `versions/kept_vX.Y_*.html` (+ git tags). Filming replays real history — load a version on camera and it *runs*. Building ahead of filming loses nothing.

---

## Phase 0 — Origin (filming starts in Korea, ~3 reels)

> Setup: idea "hits," reenacted. All artifacts pre-built and waiting in the pantry.

- **№001 — The idea.** The original numbered-joys reel on the phone → notebook sketch → feed the concept into the knowledge graph (graphify) and film the idea-web blooming. SNU-ECE-uses-AI-well coded. Hook: "서울대생이 자기가 쓰고 싶어서 만든 감성 다이어리 앱"
- **№002 — The AI first draft.** "AI 페어한테 첫 드래프트를 시켰다" — open `versions/kept_v0.0.html` live, tour it honestly, **critique what's wrong with it** (generic AI-flavored chrome). This critique launches the humanization series.
- **№003 — The catalog teaser + question.** "№600 is seeing a full moon. 당신의 번호는?" Comments become catalog submissions → submissions become the pre-launch community mint (mirrors in-app minting).

## Phase 1 — Build (4–5 component reels, one version bump each)

Each reel = one major component + its version load at the end so viewers see the app accrete:

- **300-color system** (`v0.1_colors`) — watching 300 harmonized swatches generate is the money shot.
- **Catalog + rarity grades** — common/seasonal/rare/legendary, the birding-life-list idea.
- **Minimi / character design** — sketch iterations; audience votes an outfit.
- **Room + shelf pull** — before/after of the pull animation; inherently satisfying.
- **Boards + lucky board** — dealing a board, the wild slot, manual "deal next" ritual.

Woven through, not separate reels:
- **"AI가 만든 UI vs 내가 고친 UI"** — Jaywon's hands-on token tweaking (rotation jitter, spacing, paper grain) with visible before/after. This is the authentic self-coding footage; it's real required work.
- **Debugging reels** — replay from BUILDLOG.md. Already banked: (1) the PRNG collapse — "all my art became one floating dot," (2) the SVG overflow — color bands printing over photos. Both visual, comprehensible, true. Optionally leave one real bug unfixed to solve on camera.

## Phase 2 — Branches on traction (both branches are good content)

- **If attention:** "베타테스터 100명만 먼저" recruitment → TestFlight testers get the **founding keeper mark** (already in the product spec; costs nothing; makes evangelists). Then the strongest trust format: **"you asked, I changed it"** feedback reels. Beta-progress reels. KakaoTalk 오픈채팅 for the beta cohort.
- **If no attention:** the grind pivot — hand-writing/transcreating all 150 catalog entries on camera; voiceover reading entries over card montages. This is *real required work either way* (the catalog must be human-written), so the pivot costs nothing extra.
- Either branch: 15s per-feature familiarization shorts — double as App Store preview assets and in-app help.

## Phase 3 — Launch and after (the calendar writes itself)

- **Event-night calls**: "오늘 보름달 — №600." Moon phases are a free content schedule.
- **Morning-after keeper counts**: "어젯밤 3,241명이 같은 달을 kept."
- **Monthly minting announcements**, communal film excerpts (consented), user-moment reposts, completed-board stories, rare-event captures (legendary sightings).

---

## Production system

- **Pantry**: `versions/` snapshots + git tags · `BUILDLOG.md` (every real decision/bug/before-after, stamped with its version = the shot list) · graphify graph artifact · frozen `kept_v0.0.html`.
- **Workflow**: build normally → screen-record 30s scraps per session → weekly edit block → publish on anchor day.
- **Live-rebuild sessions** (fresh session, rebuild a component on camera): a special format, not the default — replaying versions paces better. Use for the one-take "let's fix this bug" formats.

## Decisions still open

- Anchor day for the weekly reel
- Whether №001 is the origin story or the name story
- Phase 0 start date (after return to Korea)
- Account: main personal account vs new maker account (current lean: personal — the SNU/person context lives there)
