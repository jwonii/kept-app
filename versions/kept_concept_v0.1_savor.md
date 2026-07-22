# Savor — concept v0.1

*A field guide to life's small joys: collect the moments worth savoring.*

**Working title:** Savor · alternates: *Kept*, *Relish*, *№* ("Numero"), *The Little List*
(all need App Store + trademark search before committing — "Savor" is used by a food-journal app, so *Kept* may be the strongest clean option)

---

## 1. The spark

An Instagram Reel (@ihate.frogs._, saved as `~/Downloads/app_idea_reels1.mov`) — a 10-second slideshow of numbered "small joys" cards: bold black text on solid color bands, real photos sandwiched above and below.

> 496. When a person hugs back tighter. · 567. Star-gazing. · 485. The way hair looks underwater. · 600. Seeing a full moon. · 350. Handmade gifts. · 569. Kept pinky-promises. · 386. The smell after it rains.

**Engagement: 95.5K likes · 11.2K remixes · 13.1K shares** on a format that is literally a numbered list with stock-feeling clips. The demand isn't for the video — it's for the *feeling of recognition*: "yes, that one's mine too."

## 2. What Savor is

A **numbered catalog of life's savorable moments**. Each entry is a number, a phrase, and a color. You:

1. **Notice** one happening in real life (or the app nudges you — "full moon tonight"),
2. **Capture** it — photo/short video/note, auto-stamped onto that entry's color card,
3. **Keep** it in your private collection (personal-first; nothing is public by default),
4. **Optionally share** it to that moment's community wall,
5. **Relive** it through auto-made recap slideshows in the exact reel aesthetic.

It's a gratitude journal that doesn't feel like homework, and a social network with nothing to perform.

## 3. Why the numbered catalog beats a plain journal

- **Collectibility.** "№600 joins your collection · 47 of 300" — checklist psychology (birding life-lists, Pokédex) applied to noticing your own life.
- **Shared vocabulary.** A blank journal asks "what are you grateful for?" (hard). Savor asks "have you seen №600 lately?" (easy, concrete, charming). The number becomes a shorthand between friends.
- **A wall per moment, not per person.** Community organizes around *the moment* ("everyone's full moons") instead of around *people and their follower counts* — warm, comparison-free by construction.
- **Born shareable.** Every capture is already a beautiful, branded, IG-story-sized card → the export *is* the marketing (this is how Locket and BeReal spread).

Adjacent proof: gratitude apps (Presently, Grateful, How We Feel) sustain loyal niches; *1000 Awesome Things* (same content, 2008 blog) → NYT-bestselling books; BeReal/Locket proved low-performance intimate sharing scales.

## 4. The Catalog

- Launch with a **curated list of ~150–300 entries**, numbered non-sequentially between 1–999 (like the reel, it feels like an excerpt of some grander cosmic index; leaves room to grow).
- **8 categories**, each owning a color family (entries vary in shade within it):

| Category | Color anchor (sampled from the reel) |
|---|---|
| Sky & Nature | indigo `#394A91` (star-gazing) / slate violet `#585A8E` (full moon) |
| People & Love | brick red `#C53534` (hugs back tighter) |
| Senses | mint `#52C6A8` (hair underwater) |
| Food & Drink | salmon `#E27F6A` (handmade gifts card) |
| Seasons | vivid orange `#FF7613` (pinky promises card) |
| Solitude & Quiet | dusty violet `#575671` (smell after rain) |
| Firsts & Lasts | plum `#7D5BA6` (extrapolated) |
| Everyday Magic | mustard `#D9A13B` (extrapolated) |

- **Growth:** users suggest entries; a monthly community vote canonizes a handful (new numbers get "minted" — an event/ritual, and a re-engagement hook).
- Catalog authorship v1: we write it (tone control matters more than volume). Steal-with-pride sources: the reel genre, *1000 Awesome Things*, r/CasualConversation threads.

## 5. Features

### v1 (launch)
- **Catalog** — browse by category, search; each entry shows how many people have savored it.
- **Capture** — photo / short video / words-only; auto-stamped card (number + phrase + color); **private by default**, per-capture "also share to the wall" toggle.
- **My Moments** — timeline of captures + collected-numbers progress grid ("47 of 300").
- **Moment walls** — per-entry public grid; first names only; one warm reaction ("felt this"), **no counts, no followers, no comments in v1** (moderation surface stays tiny).
- **Monthly recap** — auto-generated slideshow (color card ↔ your photo, soft crossfades, music) in the reel format; save/share vertical video.
- **Share cards** — any capture exports as an IG-story-sized card/clip (subtle "savor" wordmark = growth loop).

### v1.5+
- **Contextual nudges** (the killer retention feature): full-moon calendar, "it just rained near you", golden hour, first-snow forecast, meteor showers → "Tonight's a good night for №600." (WeatherKit + astronomy math, all on-device-friendly).
- **Home-screen widget** — today's invitation card.
- **Friends circle** — small (Locket-style) mutual circle whose captures appear in a quiet "From your circle" row.
- **Yearly Wrapped** — "Your 2026, savored." (December virality spike).
- **Suggest-an-entry + monthly minting vote.**

### Anti-goals (the moat is the vibe)
No ads. No follower counts or public like counts. No algorithmic infinite feed. No filters/beautification. No streaks-guilt (gentle "3 this week", never "you broke your streak"). Notifications are rare and worth it.

## 6. Design language

- **Card anatomy:** `№ + period + phrase` in heavy grotesque type (SF/Helvetica Bold, tight leading, sentence case, period at the end), black on the entry's solid color; user media above/below the band — exactly the reel's anatomy.
- **App chrome:** near-black calm UI (`#0E0E11`), generous whitespace, the color cards are the only loud thing on screen.
- **Motion:** slow crossfades (0.6–0.9s), no bounces; recap slideshows breathe (Ken Burns on photos, ~1.3s per beat).
- **Copy voice:** quiet, second person, a little wondrous. "Kept." not "Posted!" — "№600 joins your collection."

## 7. Monetization ("if possible" — yes, carefully)

**Principle: monetize keeping, never sharing.** The social layer stays 100% free (it's the growth engine); pay for the premium *memory* experience.

### Primary: Savor+ subscription
- **Free:** unlimited captures, full catalog, walls, 1 recap/month at 720p with wordmark.
- **Savor+ · $3.99/mo · $24.99/yr · $59 lifetime:**
  - HD recaps, unlimited, with licensed music beds & custom pacing
  - Yearly Wrapped early + extended edition
  - Contextual nudges pack (moon/rain/golden-hour alerts)
  - Widgets, app icons, custom card palettes
  - Full-quality cloud backup & multi-device
- Benchmarks: calm-niche apps convert **2–5%** of MAU. 50K MAU × 3% × ~$25/yr ≈ **$37K/yr**; 500K MAU ≈ **$375K/yr**. Not a rocket — a healthy indie business with near-zero marginal cost (CloudKit offloads storage).

### Secondary: printed memories (high margin, extremely on-brand)
- **"Your year, savored"** photo book auto-laid-out from your collection (~$39–59, print-on-demand ~40–50% margin).
- Single-moment **posters/postcards** (your photo + the numbered card).
- December Wrapped → book upsell is a natural funnel.

### Later / maybe
- Gifting Savor+ (fits the sentimental audience).
- B2B wellness packs (schools/therapists use the catalog as savoring exercises) — real precedent in positive-psych "savoring" research (Bryant & Veroff), but only after consumer traction.

### Rejected on principle
Ads (kills the calm and the trust), selling/sharing data (radioactive for a diary app), pay-to-post or paid reach (corrupts the wall), sponsored moments ("№601. Your first sip of Coca-Cola") — the fastest way to make 95K people unfollow.

## 8. Social layer: safety & cold start

- **Moderation from day one:** photo-only walls (no comments) shrink the abuse surface; report/block per tile; new accounts' shares queue behind a lightweight review (automated NSFW scan → human spot-check); wall shows first name + optional city only.
- **Privacy stance:** private-by-default captures never leave the device/private cloud; location used only ephemerally for nudges, never stored on captures unless user opts in.
- **Cold start:** seed each wall with 5–10 curated captures (our own + licensed/CC); "invite one friend" moment after your first capture; the IG-export watermark does the rest.

## 9. iOS build sketch (later phase — not built yet)

- **SwiftUI**, iOS 17+; iPhone-first, portrait-only v1.
- **Data:** SwiftData/CloudKit private database for captures (free at our scale, E2E-ish privacy story, zero servers for the personal core).
- **Walls:** thin backend only for shared content — CloudKit public DB is the zero-ops option; Supabase if we need real moderation tooling/queries. Decision deferred.
- **Recap rendering:** AVFoundation composition (color card layers + photos + crossfades + audio track) on-device; export 9:16 H.264.
- **Nudges:** WeatherKit + local astronomy calc (moon phase is pure math), scheduled local notifications — no server needed.
- **Monetization:** StoreKit 2 subscription + non-consumable lifetime.
- **MVP cut-line:** catalog + capture + collection + recap + IG export ship first (fully offline-capable); walls can trail by one release if moderation isn't ready.

## 10. Open questions (next session)

1. Final name (run App Store / trademark / domain checks; hard blocker for design lock).
2. Who writes the initial 150–300 entries — us, or us + friends beta seeding? (Tone bar is high.)
3. Video captures in v1 or photos-only first? (Video doubles storage + moderation complexity.)
4. Walls at launch vs. one release later?
5. Age rating / minors policy for the social layer (likely 12+ with walls off for under-16?).

---

*Companion file: `savor_mockup.html` — clickable 6-screen prototype in this folder. Palette + card anatomy in the mockup are sampled directly from the reel frames.*
