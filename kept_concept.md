# Kept — concept v0.2 (locked spec)

*Collect the small moments worth keeping. · 자기가 쓰고 싶어서 만든 감성 다이어리.*

**Name:** Kept (working title, revelation-permitting). Prior shortlist: Sundry, Chalna(찰나), No.600.
**Status:** greenlit 2026-07-23 after full product discussion. This doc supersedes `versions/kept_concept_v0.1_savor.md`.

---

## 1. What it is

A **numbered catalog of life's savorable moments** — "№600. Seeing a full moon." in bold black type on a flat color card — where you capture your own instances (photo / ≤15s video / words), keep them privately, share them into circles or the public pool if you choose, and build a physical-feeling archive of a life quietly well-lived.

Origin: a viral IG reel format (numbered small-joys cards, 95.5K likes) + the observation that no app combines a *shared taxonomy of emotional moments* with collection mechanics, real-world synchronization, and co-op play.

**Positioning:** Instagram is your life at its best; Kept is proof your life is quietly good.

## 2. The catalog

- **~120–150 entries at launch** (density > volume), non-sequential numbers 1–999 (feels like an excerpt of a grander index; numbers are permanent identities — №600 never changes).
- **8 categories**, each owning an OKLCH hue family; every entry gets its own generated color (see §9).
- **EN/KR transcreated pairs** with equal craft — 첫눈 is not "first snowfall." Regional entries welcome (KR seasonal culture is a differentiator).
- **Entry filter**: Would someone photograph it? Is it free? Does it happen ≥ yearly? Globally legible? Beautiful in two lines on a card? (No consumerism, no brands, no toxic-positivity, nothing money- or travel-gated.)
- **Rarity grades**: common / seasonal / rare / legendary. Life-list psychology (birding): anyone can hold 40 commons; a legendary is status earned by *noticing*.
- **Feasibility metadata** per entry: season window, region/hemisphere, weather-or-astronomy dependency, predictability. Powers boards (§5) and nudges (§4).
- **Minting**: the catalog grows via community — monthly suggestion votes + global-board minting (§5) + demand-driven candidates from unnumbered moments (below), editorial final cut protects tone. Sample tone bar: `catalog_sample.md`.
- **Unnumbered moments (custom entries)** — locked 2026-07-23. Anyone can mint a custom entry for their **solo/circle** scope, always: pick a family → name it → live "did you mean" suggestions surface similar existing entries (embeddings, on-device for latency; lexical tier-0) → **"mint anyway" is never blocked** — suggestions advise, they don't gate. Custom cards render with a **blank number slot ("№___")** in a family-generated color; fully keepable, never on official boards or the public pool. **Publicization is the only gated step**: a server batch job embeds all custom phrases (multilingual — KR/EN cluster together), clusters within family (pgvector + cosine threshold), and clusters crossing a demand threshold (~200 distinct creators across many circles) surface as minting candidates with sample phrasings + counts → monthly vote → editorial canonical name (detection automatic, christening human). On mint: every clustered custom **retroactively inherits the official number** — "Your moment became №601. You were keeping it before it had a name." — and creators get the founding-keeper mark. Aggregation is privacy-clean: phrase + family + count only, never attached media; stated plainly in the privacy policy. Custom names are user content → text-moderated + reportable. **Per-entry layer promotion (locked)**: solo → circle is instant and one-way by the owner; circle/solo → public is a *submission* into the clustering→vote pipeline (shown as "공개 심사 중"); never demoted silently. The catalog tab renders three sections, personal first: 나만의 순간 → 서클의 순간 → 공식 도감.

## 3. Capture & visibility

- Capture: photo / video (≤15s hard cap, client-side HEVC compression) / words-only → stamped onto the numbered color card with date. Light editing only: crop, auto-enhance, brightness/warmth, 3–5 film presets named like times of day ("Golden", "Overcast", "Midnight"). **No beauty filters, ever.** Thin print-style white border unifies all photos.
- **Sound (locked 2026-07-23, three lanes — how we get IG-style music without IG's label deals)**: **(1) Kept Sounds** — our owned/AI-generated ambient & lo-fi beds (rain, waves, night air…), attachable to keeps and recaps, safe to burn into every export; **(2) Apple Music via MusicKit — in-app playback ONLY**: a keep can link a real song and subscribers hear it inside Kept (playback rides Apple's license), but it is **never rendered into exported files** — that would be redistribution; **(3) exports go out with Kept Sounds or silent, and users add commercial music in Instagram itself** — IG's blanket label licenses cover it there, not here. Never bundle commercial recordings; DMCA/저작권법 notice-and-takedown for UGC audio.
- **Place (locked)**: per-keep location, **opt-in per capture, off by default, neighborhood-level only** (동 단위 — exact coordinates are never stored). Shown on timeline/story-cards; the public pool stays city-level. **Place badges**: keeping the same neighborhood twice+ earns "📍성수동 keeper ×N"; event certificates may carry venue-level place with consent. iOS When-In-Use permission; **KR compliance: 위치정보법 — location-based-service provider filing (LBS 사업자 신고) with the KCC is required before launch**, plus K-PIPA handling of location as sensitive data.
- **Three layers, one rule**: audience = **Me → Circle(s) → Everyone**. Private by default. **Retroactive promotion** anytime; never silent demotion.
  - **Me**: the private index.
  - **Circles**: Setlog-style named groups; chronological feed; no algorithm, no counts.
  - **The Pool**: per-entry public walls; first-name-only; warm reaction ("felt this") without counts; no comments in v1.
- Every capture exports as an IG-story-sized card/clip with subtle wordmark — the growth loop.
- **Moments-first hierarchy (locked 2026-07-23)**: the entry page leads with its moments — the wall sits directly under the hero band, your keeps beside it; catalog rows count "moments," not just keepers. Boards keep their tab (quick access to solo/circle/global boards drives participation), but the moments under each number are the heart of the app.

## 4. Rituals & synchronization

- **Event nights**: full moons, meteor showers, first snow (regional), golden hour, rain ending — everyone gets the same nudge; walls fill in bursts. The feeling sold: "we all looked up at the same sky."
- **Dated stamps + keeper counts** on event captures: "Harvest Moon 2026 · one of 3,241 keepers." Cohort membership is the specialness engine; sameness of subject + uniqueness of frame (your note, your place) resolves the "everyone posts the same thing" worry.
- **Possibility-aware nudges**: "№386 is possible tomorrow — rain forecast." Notifications arrive only when noticing is easy; rare enough that every one is welcome.

## 5. Boards

- **Solo & circle boards**: 3×3 curated from the catalog, feasibility-guaranteed for your region/window (never an unpredictable rare as a required cell; a Sydney board never asks for first snow in July). One free reroll per person per board; extras earned via blackouts. **Never paid rerolls** (profit-from-frustration + co-op pay-pressure + paid-randomness regulation — rejected on principle).
- **Wild slot**: a bonus 10th cell any rare find fills for extra credit. Chasing legendaries stays magical; needing them never happens.
- **Completion ritual**: last cell fills → board gets its completion stamp (date + members) → **stays on screen, finished** → someone presses **"Deal the next board"** (manual, human, savored). Monthly auto-refresh as fallback for stuck boards. Cleared boards archive into the room as miniature 3×3 trophies.
- **Lucky Board**: monthly, **same 9 for everyone**, revealed at month start. Prize tiers by lines (1 line = dated stamp, 2 lines = exclusive frame, blackout = big unlocks — exact table TBD). Free-only randomness: the wager is noticing your own life. No paid entries ever (also keeps us out of loot-box/odds-disclosure regulation, Apple 3.1.1 + KR 2024 probability-item law).
- **Global boards**: public seasonal boards where each cell has a community threshold (№600 needs 10,000 keepers). On completion: **(a)** a new number is minted by community vote — "№601, minted by the Autumn 2026 board"; **(b)** the **communal film** — auto-montage from consenting wall captures ("The night we all looked up — 12,481 moons"); **(c)** personalized rewards, shipped one by one: **keeper certificate card** (your capture, your keeper number, the date), **event room object** (moon lamp, rain jar — contributors only, dated), **founding-keeper mark** on the minted number.

## 6. The room (미니홈피 reborn)

- Side-view paper diorama slightly wider than the screen. Main viewpoint: **the shelf**.
- **Volumes**: user-curated, user-titled collections ("Summer with Dana") — spine shows title + color, **thickness grows with contents**. Tap → the volume slides out with weight (400–600ms, one haptic) and opens into a flippable stack of stamped cards. Curation is manual (a shelf means someone chose this); one auto-volume ("This Year") so it's never empty.
- **Trophy ledge**: completed boards as mini 3×3s, certificates, event objects.
- **Radio object = BGM control** (controls-as-furniture): ambient loops (rain, waves, night air, lo-fi), 60–90s seamless; produced via AI music platforms (paid tier for commercial rights).
- **The minimi & room (re-locked 2026-07-23: voxel 미니룸)**: a **Cyworld/아이러브커피/CoC-viewpoint dimetric grid room** rendered as voxels — tile-hop pathfinding movement (BFS), **heights** (a loft platform reached by a climbable ladder), **everything placeable** in edit mode including bookcases (whose books ARE your volumes), trophy stands (top face = your latest completed board), rug/plant/lamp/table/cushion/radio/moon-lamp. **Voxel minimi** with layered creator (skins × hair × colors × tops × accessories, earned/event labels), facing-aware (eyes only toward camera), tap → heart + speech bubble. Affection details: window with tonight's moon, **the latest keep hangs framed on the wall**, lamp toggles warm light, radio plays synthesized ambience. One-SVG painter's-algorithm rendering (structural fix for overlay z-fights). **v0.11 additions (locked)**: 21×21 world with three furnished zones (living / reading corner / loft), lerped **follow-camera with zoom (50–180%)**, and a fine-voxel minimi (~30 boxes: pants/skirt bottoms, shoes, ponytail, earring, a smile). **Never on the cards** — cards stay pure print.
- **Room v1 cut**: one layout, one shelf, auto-placed trophies, titled volumes with pull animation, 3–4 BGMs, idle minimi. Skins/wallpaper/rearranging later.
- Convergence: a titled volume **is a photo book that doesn't exist yet** — "print this volume" becomes one-tap goods commerce later.

## 7. Recaps & artifacts

Monthly auto-recap slideshow in the reel format (color card ↔ your capture, slow crossfades, ambient audio) exportable as 9:16 video; yearly Wrapped-style "Your 2026, kept." Exports: stamped cards, filled boards, keeper certificates, recap videos — every artifact is an ad someone chose to post.

## 8. Onboarding (all visible, nothing time-gated)

- **Do-first onboarding**: the walkthrough *is* the first capture — "What did you savor today?" → five easy numbers → capture → stamp → "Kept. Your first. There are 149 more to find." → one overview card. 60 seconds.
- **Full surface from install**: all tabs live, first board dealt, Lucky Board running, room standing. People evaluate by features; hide nothing. (Decision: feature *gating* rejected; attention *sequencing* via layout + empty states instead.)
- **Empty states teach**: each feature explains itself printed inside its own empty state, where the hand-drawn illustrations live. No modal tours, no tooltip chases.
- **The Field Guide**: an in-app manual page listing every system (rarity, wild slots, minting, the room) — for evaluators and the curious; also home of the 300-color wall.
- Skippable 3-card intro for people who want the map first. App Store screenshots/preview carry pre-install evaluation.

## 9. Design language

- **Paper field-guide UI**: warm paper ground, near-black warm ink, hairline borders, faint paper grain; **flat entry colors are the only color in the app**. Light/dark **toggleable** (paper ↔ night; cards identical in both).
- **Typography**: grotesque Latin (Helvetica-energy) + **Pretendard** for Korean (Apple SD Gothic Neo fallback). The period in "600. Seeing a full moon." is sacred.
- **OKLCH color system**: each category owns a hue range; each entry gets hue-within-family + lightness/chroma inside a band tuned so near-black text always passes contrast → ~300 distinct, harmonious, guaranteed-readable colors from a formula. Demo: `versions/kept_v0.1_colors.html`.
- **Deliberate imperfection**: half-degree card tilts, asymmetric margins, one oversized element per screen, print-border photos. Anti-AI-UI tells: uniform rounded cards, pill soup, gradient accents — banned.
- **Motion**: 200ms micro / 600ms crossfade macro, zero bounce. The capture verb is *stamping* — one solid haptic.
- **Voice**: quiet, second person, a little wondrous. "Kept." not "Posted!" KR voice equally crafted (담다/모으다 feeling).
- **Mascot boundary**: minimi lives in room/widget/marketing, never on cards.

## 10. Monetization (function free forever)

- **No ads. No tiers. No paid randomness. No tracking SDKs** (stated proudly).
- Later, in order: **(a)** cosmetic packs — room skins, paper/ink sets, minimi outfits (IAP; ~15% via Small Business Program) — KakaoTalk-theme-economy culturally proven; earned-vs-paid mix keeps zero repulsion; **(b)** **printed year-books & goods** from shelf volumes (physical → outside Apple IAP entirely, real margins, print-on-demand); **(c)** tip jar (weak in KR; low expectations).
- Regulatory notes: digital goods must use Apple IAP; physical must not; paid random items trigger odds-disclosure regimes (we never have them).

## 11. Growth

- **Founder-led numbered devlog** (제작기 №001…) — full plan in `reels_plan.md`. SNU hook first wave; "만드는 사람" persona long-term; AI disclosure proactive ("1인 개발, AI와 함께") with the "AI가 만든 UI vs 내가 고친 UI" series as standing proof of human craft.
- Micro-creator seeding (disclosed — 뒷광고 rule absolute), Spark Ads on proven organic, App Store pre-order 2–4 weeks out, **App Store feature pitch** (calm/beautiful/native/zero-tracking — editorial's favorite genre; a real lottery ticket).
- Event nights as a free press calendar. Pre-launch community minting from reel comments.

## 12. Technical sketch

- **Client**: SwiftUI, iOS 17+, portrait v1. Android at traction (backend already OS-agnostic). On-device: HEVC compression, poster frames, recap rendering (AVFoundation), moon-phase math, film presets (Core Image).
- **Backend**: Supabase-style (Postgres + auth + RLS enforcing Me/Circle/Pool at the database layer) + **R2-class object storage (free egress) + CDN** for media. Seoul region.
- **Auth**: Sign in with Apple (required by rule 4.8) + Google + Kakao via managed auth; account-linking UX for same-email multi-provider. Skip Facebook initially.
- **Moderation (locked as MUST-IMPLEMENT, launch-blocking)** — seven layers: (1) on-device pre-screen (Apple Sensitive Content Analysis); (2) automated scan on every upload to any shared surface — circle and pool — for porn/gore/violence/drugs/gambling (Hive/Rekognition-class, ~$1–3/1k); (3) **CSAM hash-matching lane with legal reporting** (non-negotiable); (4) KR/EN text moderation on notes and custom-entry names (lists + classifier — 초성체/leet evasion needs the classifier); (5) report → instant hide → review queue, new-account first-posts queue on the pool; (6) **user-level blocking** — Apple UGC guideline 1.2 requires all four of report/block/filter/published-contact or rejection; (7) structural starvation: no DMs, no comments, no clickable links, first-names only, customs never reach strangers. Strikes → posting freeze → ban, actions logged for appeal. KR: 청소년보호책임자 at threshold, 방심위-compliant takedown, 14+ gate.
- **Ops**: Docker image → serverless containers (Cloud Run/Fly), scale-to-zero; GitHub Actions CI (test on push) + Fastlane → TestFlight; migrations via CLI. **No Kubernetes** until many self-hosted services exist (deliberate).
- **Cost reality**: 1K users ≈ hobby budget (<$25/mo); viral (1M) ≈ $1–2K/mo with free-egress storage + client-side compression. Moderation is the real scale cost; caps + no-comments keep it survivable.

## 13. Release ladder (nothing cut, everything sequenced)

- **v1.0**: catalog + capture (photo/video/words, presets) + collection + circles + pool walls + recap export + solo/circle boards with wild slot + room-lite (shelf, volumes, trophies, radio, idle minimi) + do-first onboarding + Field Guide.
- **v1.1**: Lucky Board, keeper certificates, minimi walking/interactions, widget.
- **v1.2**: global boards + minting + communal films, yearly Wrapped, cosmetic economy start.
- Realistic solo timeline: 4–6+ months to v1.0 alongside reels cadence (and AI GLASS — sequencing is Jaywon's call).

## 14. Honest odds (recorded so we stay sober)

Novelty: high in combination — the shared numbered taxonomy is the original piece. Viral: ~5–10% first-year with good execution; center of distribution = beloved niche (thousands–tens of thousands, high retention). Floor: polished portfolio app a small community loves, near-zero run cost. The deciders: onboarding discipline + distribution consistency, not mechanics. #1 risk: complexity overwhelm → solved by do-first onboarding + empty-state teaching. #2: day-8 habit → event nudges + boards. #3: cold start → seeded walls, founding keepers, reel audience. #4: solo scope → the ladder. #5: distribution → weekly cadence, no exceptions.

## 15. Open items

Lucky-board prize table · anchor day for reels · final name check (App Store/trademark/domain for "Kept") · beta cohort size/date · exact catalog list (sample of 30 done → write remaining ~120 in workshop with Jaywon).

---

*Files: `kept_mockup.html` (working mockup) · `versions/` (frozen milestones + tags) · `catalog_sample.md` · `BUILDLOG.md` · `reels_plan.md`.*
