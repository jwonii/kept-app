# Kept Catalog Review — 120 Drafted Entries

*Editorial review of `catalog/draft-a.json` (60 entries, `claude-2`) and `catalog/draft-b.json` (60 entries, `claude-3`) against `catalog_sample.md`, `kept_concept.md` §2, and `catalog/README.md`. All verdicts and rewrites below are **Proposals** for Jay's final cut; neither draft file was modified.*

---

## Summary

- **Reviewed:** 120 drafted entries (60 from `draft-a.json`, 60 from `draft-b.json`).
- **Verdicts:** **82 keep · 16 fix · 22 cut** → **98 surviving drafts** (+ 30 in `sample.json` = **128 total**, leaving room for ~15–22 targeted additions and 1–2 more legendaries to reach the 120–150 launch target).
- **Joint checker blocker (Fact):** `draft-a.json` №617 and `draft-b.json` №438 share identical KR text (`"골목 끝을 지워버린 안개."`), which causes `check.py` to fail when both drafts are validated together. Cutting №438 resolves it.
- **Biggest patterns found:**
  1. **Six direct cross-file duplicates** across the two drafts (puddle sky, fog, window frost, pavement flower/dandelion, first evening star, animal/whale cloud) plus one intra-file duplicate (`quiet` №86 vs №556).
  2. **Three families thin out after cuts:** **Everyday Magic** (9 survivors, only 4 board-eligible including `sample.json`), **Firsts & Lasts** (10 survivors, skewed 8:5 toward lasts over firsts), and **Senses** (11 survivors, 0 rares).
  3. **Season & board gaps:** **Seasons** is strong overall (0 cuts) but has only **1 board-eligible summer entry** (`№698`); **Solitude & Quiet** is 100% common (0 seasonal, 0 rare); and there is currently **no scheduled meteor-shower entry** despite `kept_concept.md` §4 naming meteor showers as a flagship event night (fix proposed on №973).

---

## Shortlist — 20 Strongest

Selected from `keep` entries for photographability, quiet wonder, two-line card beauty, and equal EN/KR craft (2–3 per family; 11 from `draft-a`, 9 from `draft-b`).

| № | Family | Source | EN | KR | Why it stands out |
|---:|---|---|---|---|---|
| 23 | sky | draft-a | A sunset the whole street stopped for. | 다들 멈춰 서서 찍던 노을. | Communal sky moment; KR `"찍던"` nails the real-life scene. |
| 17 | sky | draft-a | The blue hour, just before dark. | 해 지고 잠깐, 온통 파란 시간. | Computable daily twilight trigger; effortless native KR without loanwords. |
| 289 | sky | draft-a | A puddle holding the whole sky. | 하늘이 통째로 담긴 웅덩이. | Rain-forecastable photo classic; beats duplicate №966. |
| 3 | love | draft-a | The hands that raised you. | 나를 키운 손. | Quiet, timeless, deeply photographable; earns its single-digit number. |
| 187 | love | draft-a | Someone already there, waiting for you. | 먼저 나와 기다리던 사람. | Instantly recognizable warmth in a single street-level frame. |
| 211 | love | draft-a | One umbrella, two people, one wet shoulder. | 둘이 쓴 우산, 젖은 한쪽 어깨. | Cinematic rhythm in both languages; rain-forecastable. |
| 607 | sense | draft-a | A hand sunk deep in dry rice. | 쌀통에 손을 푹 넣는 느낌. | Quirky, tactile, weirdly universal, surprisingly photographable. |
| 919 | sense | draft-a | The hush after heavy snow. | 눈 쌓인 아침의 고요. | Evocative winter-morning stillness; weather-forecastable. |
| 271 | food | draft-a | Noodles eaten off the pot lid. | 냄비 뚜껑에 덜어 먹는 라면. | Textbook KR-first cultural entry; explains cleanly in EN, hits home in KR. |
| 95 | food | draft-a | Fruit someone cut up for you. | 말없이 깎아다 준 과일 한 접시. | Quiet family love through food; `"말없이 깎아다 준"` is standout KR craft. |
| 853 | food | draft-a | Peeling tangerines under a blanket. | 이불 속에서 까먹는 귤. | Iconic winter comfort; instantly photographable and seasonal. |
| 394 | season | draft-b | The last persimmon, left on the tree for the magpies. | 까치밥으로 남겨둔 감 하나. | Standout KR-first seasonal entry; striking orange-on-sky visual. |
| 574 | season | draft-b | The first evening it's still light after dinner. | 저녁을 먹고 나와도 아직 환한 날. | Universal spring threshold; computable by latitude (`astronomy`/`scheduled`). |
| 876 | season | draft-b | A snowman made by someone you'll never meet. | 누군가 만들어 두고 간 눈사람. | Warm, observant, free; pure Kept sensibility. |
| 268 | quiet | draft-b | The street before anyone is up. | 아직 아무도 없는 새벽 골목. | Clean, moody dawn photography; universally free. |
| 492 | quiet | draft-b | Sitting on the floor because that's where the sun is. | 햇볕을 따라 조금씩 옮겨 앉는 오후. | Both EN and KR shine independently as transcreated lines. |
| 228 | first | draft-b | A new leaf on the plant you almost gave up on. | 포기할 뻔한 화분에서 올라온 새잎. | Tender, photographable rare delight; textbook wild-slot material. |
| 912 | first | draft-b | The last day of a good pair of shoes. | 나를 여기까지 데려다준 신발의 마지막 날. | One of the best KR lines in the set; smartly `boardRequired: false`. |
| 194 | magic | draft-b | A small rainbow thrown by a glass of water. | 물컵이 바닥에 그린 무지개. | Free, domestic, quietly wondrous; great sunny-day photo. |
| 904 | magic | draft-b | The second the streetlights all come on. | 가로등이 한꺼번에 켜지는 순간. | Computable dusk trigger (`astronomy`/`scheduled`); great 15s clip. |

---

## Duplicate & Overlap Map

### Direct duplicates (same moment — cut the weaker one)

| Moment | Keep / Fix | Cut | Why the winner wins |
|---|---|---|---|
| Sky reflected in a puddle | **№289** (`sky`, draft-a) | **№966** (`magic`, draft-b) | Better family (`sky`) and smoother KR (`담긴` > `담은`). |
| Fog erasing the street end | **№617** (`sky`, draft-a) | **№438** (`quiet`, draft-b) | Identical KR breaks `check.py`; №617 has right family (`sky`), rarity (`c`), and tighter EN. |
| Window frost | **№36** (`season`, draft-b) | **№907** (`sky`, draft-a) | Accurate KR (`성에꽃` for glass frost vs outdoor `서리꽃`) and better family (`season`). |
| Flower in pavement cracks | **№518** (`season`, draft-b) | **№451** (`sky`, draft-a) | More specific and charming voice (`"A dandelion that chose the pavement."`). |
| First evening star | **№9** (`sky`, draft-a) | **№290** (`first`, draft-b) | Foundational number, natural home (`sky`), cleaner KR (`"제일 먼저 뜬 별 하나."`). |
| Animal-shaped cloud | **№147** (`sky`, draft-a, *fix*) | **№256** (`magic`, draft-b) | Any animal is repeatable yearly; borrow №256's cleaner `"누가 봐도"` KR phrasing for №147. |
| Last one awake at night | **№86** (`quiet`, draft-b) | **№556** (`quiet`, draft-b) | Same late-night solitude; №86 gives a concrete photo anchor (one lamp on). |

### Notable near-overlaps (cross-file and vs `sample.json`)

- **Indoor sunlight (3 entries):** `draft-a` №313 (cut), `draft-b` №492 (keep), `draft-b` №930 (keep). Cutting №313 leaves two distinct angles (winter light geometry vs following a sun patch).
- **Zero-wait commute luck (3 entries):** `sample.json` №274 (green lights), `draft-b` №72 (bus, cut), `draft-b` №136 (elevator, cut). Cutting both keeps №274 fresh.
- **Pillow / bedding (3 entries):** `sample.json` №44 (clean sheets), `draft-a` №81 (cold side, cut), `draft-b` №324 (nap hollow, fix).
- **Dogs (2 entries):** `draft-a` №463 (tail at door — pet-gated, cut) vs `draft-b` №628 (stranger's dog — free/universal, keep).
- **Old friend (2 entries):** `sample.json` №415 (keep) vs `draft-a` №867 (cut).
- **Written notes/letters in `love` (4 entries, all distinct enough to keep, but watch density):** `sample.json` №350 (handmade gifts), №305 (kitchen table note), №751 (year-end card), №937 (old letter in drawer).
- **Walking solitude (2 entries, both kept):** `sample.json` №411 (walk with no destination) and `draft-b` №738 (taking the long way home on purpose) sit close together; Jay can trim №738 if `quiet` feels walk-heavy.
- **Stationery (4 entries, all kept/fixed):** `sample.json` №777 (new notebook), `draft-a` №449 (pencil scratch), `draft-b` №614 (one handwritten line), `draft-b` №162 (stubby pencil). Distinct senses/angles, worth keeping an eye on balance.
- **Cicadas (2 entries, both kept/fixed):** `draft-a` №843 (summer sound) and `draft-b` №754 (rare molting sight) complement rather than duplicate each other.

---

## Family Health & Gaps

Counts below combine `sample.json` (30) + surviving drafts (`keep` + `fix` = 98) = **128 total**.

| Family | Sample | Draft keep+fix | Draft cut | Combined total | Combined `c / s / r / l` | Board-eligible (`true` as drafted) | Assessment |
|---|---:|---:|---:|---:|---|---:|---|
| Sky & Nature (`sky`) | 3 | 13 | 2 | **16** | 10 / 3 / 3 / 0 | 11 | **Strong.** Rich photo prompts and weather/sky nudges. Reframing №973 adds a scheduled meteor-shower event night. |
| People & Love (`love`) | 4 | 13 | 2 | **17** | 12 / 3 / 2 / 0 | 15 | **Strong, watch density & sensitivity.** Slightly heavy on notes/letters; consider `boardRequired: false` on №3 and №815 for users estranged from or far from family. |
| Senses (`sense`) | 4 | 11 | 4 | **15** | 12 / 3 / 0 / 0 | 15 | **Thinning & 0 rares.** Lost 4 entries to unphotographability/overlaps. Needs 2–3 vivid outdoor/tactile additions (and 1 rare sensory find). |
| Food & Drink (`food`) | 4 | 14 | 1 | **18** | 13 / 4 / 1 / 0 | 17 | **Strongest family.** Grounded, visually varied, great KR-regional craft (№271, №321, №853, №941). |
| Seasons (`season`) | 5 | 15 | 0 | **20** | 4 / 14 / 2 / 0 | 18 | **Strongest craft, uneven seasons.** 0 cuts, but summer is thin: Spring 5 / **Summer 3** / Autumn 6 / Winter 6 — and only **1 summer entry** (`№698`) is `boardRequired: true`. |
| Solitude & Quiet (`quiet`) | 3 | 13 | 2 | **16** | 16 / 0 / 0 / 0 | 14 | **Cohesive, flat rarity.** 100% common (0 seasonal, 0 rare) and leans indoor/night. Could use 1–2 seasonal or rare quiet moments. |
| Firsts & Lasts (`first`) | 3 | 10 | 5 | **13** | 9 / 3 / 1 / 0 | 11 | **Thin & lopsided.** 5 cuts left 8 lasts vs only 5 firsts (10 board-eligible after fixing №162). Needs 4–5 concrete, free, yearly *firsts*. |
| Everyday Magic (`magic`) | 4 | 9 | 6 | **13** | 9 / 0 / 3 / 1 | **4** | **Thinnest family (priority refill).** 6 cuts left only 9 drafts and only **4 board-eligible entries** total (`№101`, `№194`, `№716`, `№904`). Needs 5–6 playful, photographable, board-safe commons. |
| **Total** | **30** | **98** | **22** | **128** | **85 / 30 / 12 / 1** | **105** | Room for ~15–22 replacements plus 1–2 legendaries to hit the 120–150 launch target. |

*Rarity breakdown (Fact):* `sample.json` has `18c / 7s / 4r / 1l` (30). Surviving drafts (`keep` + `fix`) have `67c / 23s / 8r / 0l` (98). Combined = **85c (66.4%) · 30s (23.4%) · 12r (9.4%) · 1l (0.8%) = 128 entries** — close to the ~70 / ~20 / ~8 / 2–3 legendary target once ~15–20 common replacements and 1–2 legendaries (e.g., aurora, total lunar eclipse) are added.

### Metadata & board-safety notes (for Jay when editing JSON)
- **Family-sensitive `boardRequired`:** №3 (*The hands that raised you*) and №815 (*The whole family around one holiday table*) are great keeps, but setting `boardRequired: false` prevents a board from forcing a painful or impossible cell on someone estranged from or living far from family.
- **Minor predictability tweak:** №823 (*Geese crossing the sky in a V*) has `dependency: "none"` with `predictability: "forecastable"`; `"available"` matches `catalog/README.md` more cleanly.
- **Fare caveat on №142:** *Being the last one on the late bus* costs a transit fare, though it's an everyday urban staple and `boardRequired: false` prevents forcing a ride.

---

## All 120 Entries — By Family

Every drafted entry appears once below. Each `fix` includes a one-line reason and suggested EN/KR wording; each `cut` includes a one-line reason.

### 1. Sky & Nature (`sky` — `draft-a.json`, 15 entries: 10 keep · 3 fix · 2 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 23 | c | A sunset the whole street stopped for. | 다들 멈춰 서서 찍던 노을. | **keep** | — |
| 147 | c | A cloud that is clearly an animal. | 아무리 봐도 동물 모양인 구름. | **fix** | KR `"아무리 봐도"` sounds defensive vs `"누가 봐도"`, and clouds aren't `forecastable`. → EN: `"A cloud that is clearly an animal."` / KR: `"누가 봐도 동물 모양인 구름."` (`predictability: "available"` or `"unpredictable"`). |
| 361 | c | The moon, out in the afternoon. | 대낮에 떠 있는 달. | **keep** | — |
| 705 | c | Sunlight coming down in beams. | 구름 사이로 쏟아지는 빛줄기. | **fix** | EN `"coming down in beams"` reads flat next to the vivid KR. → EN: `"Shafts of sunlight breaking through the clouds."` / KR: `"구름 사이로 쏟아지는 빛줄기."` |
| 17 | c | The blue hour, just before dark. | 해 지고 잠깐, 온통 파란 시간. | **keep** | — |
| 289 | c | A puddle holding the whole sky. | 하늘이 통째로 담긴 웅덩이. | **keep** | *(Wins over duplicate `draft-b` №966.)* |
| 451 | c | A flower growing through the pavement. | 보도블록 틈에 핀 꽃. | **cut** | Duplicate of `draft-b` №518, which is more specific and has stronger card voice. |
| 9 | c | The first star of the evening. | 제일 먼저 뜬 별 하나. | **keep** | *(Wins over duplicate `draft-b` №290.)* |
| 533 | c | Sunlight through the leaves. | 나뭇잎 사이로 부서지는 햇살. | **keep** | — |
| 617 | c | Fog that swallows the end of the street. | 골목 끝을 지워버린 안개. | **keep** | *(Wins over duplicate `draft-b` №438.)* |
| 823 | s | Geese crossing the sky in a V. | 줄지어 날아가는 기러기 떼. | **keep** | *(Optional metadata tweak: `predictability: "available"`.)* |
| 679 | s | A spiderweb strung with dew. | 이슬이 알알이 맺힌 거미줄. | **keep** | — |
| 907 | s | Frost drawing on the window. | 창문에 핀 서리꽃. | **cut** | Duplicate of `draft-b` №36, which uses the accurate KR term (`성에꽃` vs outdoor `서리꽃`) and fits `season` better. |
| 973 | r | A shooting star, gone before the wish. | 소원 빌 틈도 없던 별똥별. | **fix** | Near-impossible to photograph on a phone and misses §4's scheduled meteor-shower event nights. → EN: `"Staying up for a meteor shower."` / KR: `"별똥별 떨어지길 기다린 밤."` (`predictability: "scheduled"`, `boardRequired: true`). |
| 889 | r | A ring around the moon. | 달무리 진 밤. | **keep** | — |

---

### 2. People & Love (`love` — `draft-a.json`, 15 entries: 12 keep · 1 fix · 2 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 3 | c | The hands that raised you. | 나를 키운 손. | **keep** | *(Consider `boardRequired: false` for users far from or who lost parents.)* |
| 111 | c | The last bite, saved for you. | 나 먹으라고 남겨둔 마지막 한 입. | **keep** | — |
| 259 | c | “Text me when you get home.” | “도착하면 연락해.” | **keep** | — |
| 37 | c | Laughing until no sound comes out. | 소리도 안 나올 만큼 웃은 날. | **keep** | — |
| 187 | c | Someone already there, waiting for you. | 먼저 나와 기다리던 사람. | **keep** | — |
| 211 | c | One umbrella, two people, one wet shoulder. | 둘이 쓴 우산, 젖은 한쪽 어깨. | **keep** | — |
| 305 | c | A note left on the kitchen table. | 식탁 위에 남겨둔 쪽지. | **keep** | — |
| 463 | c | A tail wagging at the door. | 현관까지 마중 나온 꼬리. | **cut** | Gated by dog ownership (not free/universal), misuses `region` (`"Homes with a dog"`), and overlaps `draft-b` №628. |
| 541 | c | Someone asleep on your shoulder. | 내 어깨에 기대 잠든 사람. | **keep** | — |
| 629 | c | The group photo nobody was ready for. | 아무도 준비 안 된 단체 사진. | **fix** | KR `"아무도 준비 안 된"` reads slightly like a direct translation of "nobody was ready." → EN: `"The group photo nobody was ready for."` / KR: `"하나둘셋 전에 찍힌 단체 사진."` |
| 815 | s | The whole family around one holiday table. | 온 식구가 둘러앉은 명절 상. | **keep** | *(Consider `boardRequired: false` for solo/estranged users.)* |
| 365 | s | “Happy Birthday,” sung off-key. | 음이 하나도 안 맞는 생일 축하 노래. | **keep** | — |
| 751 | s | A handwritten card at the end of the year. | 연말에 받은 손글씨 카드. | **keep** | — |
| 937 | r | An old letter you forgot you kept. | 서랍에서 나온 옛 편지. | **keep** | — |
| 867 | r | Running into a friend you'd lost touch with. | 길에서 우연히 마주친 옛 친구. | **cut** | Too close to `sample.json` №415 (old friend), rarely happens yearly, and awkward to photograph on the spot. |

---

### 3. Senses (`sense` — `draft-a.json`, 15 entries: 9 keep · 2 fix · 4 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 81 | c | The cold side of the pillow. | 베개를 뒤집으면 나오는 시원한 쪽. | **cut** | Fails photographability (coldness can't be shown on a plain pillow) and overlaps `draft-b` №324 and `sample.json` №44. |
| 139 | c | Rain drumming on an umbrella. | 우산 위로 톡톡 떨어지는 빗소리. | **keep** | — |
| 221 | c | The smell of an old book. | 오래된 책을 펼치면 나는 냄새. | **fix** | KR is a bit wordy for a two-line card. → EN: `"The smell of an old book."` / KR: `"오래된 책에서 나는 종이 냄새."` |
| 55 | c | Both hands around a warm mug. | 두 손으로 감싼 머그잔의 온기. | **keep** | — |
| 313 | c | Window sun on your face. | 창가에 앉아 얼굴로 받는 햇볕. | **cut** | Redundant with stronger indoor-sunlight entries (`draft-b` №492, №930), leans selfie-heavy, and KR `"얼굴로 받는 햇볕"` reads stiffly. |
| 173 | c | A breeze that lifts the curtains. | 커튼을 부풀리는 바람. | **keep** | — |
| 607 | c | A hand sunk deep in dry rice. | 쌀통에 손을 푹 넣는 느낌. | **keep** | — |
| 555 | c | Popping bubble wrap. | 뽁뽁이 터뜨리는 소리. | **cut** | Tied to package unboxing/waste and feels more "oddly satisfying meme" than Kept's quiet-wonder bar. |
| 397 | c | The smoke of a candle just blown out. | 방금 끈 촛불의 냄새. | **keep** | — |
| 29 | c | Shoes off, after a long day. | 긴 하루 끝에 신발을 벗는 순간. | **keep** | — |
| 449 | c | The scratch of pencil on paper. | 사각사각, 연필 소리. | **keep** | — |
| 727 | s | Bare feet on summer grass. | 맨발에 닿는 여름 잔디. | **keep** | — |
| 919 | s | The hush after heavy snow. | 눈 쌓인 아침의 고요. | **keep** | — |
| 843 | s | Cicadas at full volume. | 귀가 먹먹한 매미 소리. | **fix** | KR `"귀가 먹먹한"` leans slightly unpleasant/overwhelming rather than a savorable summer sound. → EN: `"Cicadas at full volume."` / KR: `"온 동네를 채우는 매미 소리."` |
| 961 | r | A smell that takes you back to childhood. | 맡자마자 어린 시절로 돌아가는 냄새. | **cut** | Too abstract and unphotographable — captures an internal memory rather than a concrete moment. |

---

### 4. Food & Drink (`food` — `draft-a.json`, 15 entries: 11 keep · 3 fix · 1 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 271 | c | Noodles eaten off the pot lid. | 냄비 뚜껑에 덜어 먹는 라면. | **keep** | — |
| 583 | c | The crispy rice at the bottom of the pot. | 바닥까지 긁어 먹는 누룽지. | **keep** | — |
| 433 | c | Curry that got better overnight. | 하룻밤 지나 더 맛있어진 카레. | **keep** | — |
| 125 | c | A midnight snack by fridge light. | 냉장고 불빛 아래 몰래 먹는 야식. | **fix** | KR `"몰래"` introduces a mild guilt undertone absent from EN (cf. reject list's guilt-framed rule). → EN: `"A midnight snack by fridge light."` / KR: `"냉장고 불빛 아래서 먹는 야식."` |
| 13 | c | Cold water when you're truly thirsty. | 목이 탈 때 들이켜는 찬물 한 잔. | **keep** | — |
| 345 | c | A fried egg with crispy edges. | 가장자리가 바삭한 계란 프라이. | **keep** | — |
| 95 | c | Fruit someone cut up for you. | 말없이 깎아다 준 과일 한 접시. | **keep** | — |
| 667 | c | Cheese that just keeps stretching. | 끝없이 늘어나는 치즈. | **cut** | Feels more like an Instagram "cheese pull" cliché than Kept's quiet, unperformed tone. |
| 49 | c | Butter melting into hot toast. | 토스트 위로 스르르 녹는 버터. | **keep** | — |
| 511 | c | A packed lunch, eaten outside. | 밖에 나가 먹는 도시락. | **fix** | KR `"밖에 나가 먹는 도시락."` reads flat and literal next to the tone bar. → EN: `"A packed lunch, eaten outside."` / KR: `"바람 쐬며 펼친 도시락."` |
| 7 | c | Lifting the lid on fresh rice. | 갓 지은 밥, 뚜껑을 여는 순간. | **keep** | — |
| 789 | s | Watermelon, cut for everyone. | 다 같이 둘러앉아 먹는 수박. | **keep** | — |
| 853 | s | Peeling tangerines under a blanket. | 이불 속에서 까먹는 귤. | **keep** | — |
| 321 | s | The first soup that smells of spring greens. | 냉이 향 올라오는 된장국. | **fix** | EN `"soup that smells of spring greens"` sounds slightly clunky next to the effortless KR. → EN: `"The first pot of soup that smells like spring."` / KR: `"냉이 향 올라오는 된장국."` |
| 955 | r | Cracking an egg and finding two yolks. | 톡 깼더니 노른자가 두 개. | **keep** | *(Works well as `rar: r`, `boardRequired: false` wild-slot delight.)* |

---

### 5. Seasons (`season` — `draft-b.json`, 15 entries: 13 keep · 2 fix · 0 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 36 | s | Frost flowers on the window. | 창문에 핀 성에꽃. | **keep** | *(Wins over duplicate `draft-a` №907.)* |
| 108 | s | The first morning you can see your breath. | 입김이 처음 보인 아침. | **keep** | — |
| 172 | c | The night the thick blanket comes back out. | 두꺼운 이불을 다시 꺼낸 밤. | **keep** | — |
| 246 | s | One yellow leaf on a tree that's still green. | 아직 푸른 나무에 먼저 물든 잎 하나. | **keep** | — |
| 318 | s | A whole street of ginkgo gold. | 노랗게 물든 은행나무 길. | **keep** | — |
| 394 | s | The last persimmon, left on the tree for the magpies. | 까치밥으로 남겨둔 감 하나. | **keep** | — |
| 452 | s | Magnolia buds, still in their fur coats. | 아직 털옷을 벗지 않은 목련 봉오리. | **fix** | KR `"아직 털옷을 벗지 않은"` reads slightly like a translation of EN `"still in their fur coats."`. → EN: `"Magnolia buds, still in their fur coats."` / KR: `"솜털을 두른 겨울 목련 봉오리."` |
| 518 | c | A dandelion that chose the pavement. | 보도블록 틈에 핀 민들레. | **keep** | *(Wins over duplicate `draft-a` №451.)* |
| 574 | s | The first evening it's still light after dinner. | 저녁을 먹고 나와도 아직 환한 날. | **keep** | — |
| 636 | s | Petals stuck to the windshield after rain. | 비 그친 아침, 차창에 붙은 꽃잎. | **keep** | — |
| 698 | c | The shade of one big tree at noon. | 한여름 한낮, 큰 나무 한 그루의 그늘. | **fix** | KR repeats `한` three times (`한여름 한낮 ... 한 그루`), making the rhythm clunky. → EN: `"The shade of one big tree at noon."` / KR: `"한여름, 큰 나무 아래 짙은 그늘."` |
| 754 | r | A cicada climbing out of its old self. | 허물을 벗고 나오는 매미. | **keep** | — |
| 812 | s | Your footprints, first across the snow. | 아무도 밟지 않은 눈 위의 내 발자국. | **keep** | — |
| 876 | s | A snowman made by someone you'll never meet. | 누군가 만들어 두고 간 눈사람. | **keep** | — |
| 930 | c | Winter sun reaching all the way across the room. | 겨울이라 방 안 깊숙이 들어온 햇살. | **keep** | — |

---

### 6. Solitude & Quiet (`quiet` — `draft-b.json`, 15 entries: 12 keep · 1 fix · 2 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 14 | c | A long bench, all yours. | 혼자 앉은 긴 벤치. | **keep** | — |
| 86 | c | The last lamp on in the house. | 온 집에 하나 남은 불빛. | **keep** | *(Wins over duplicate №556.)* |
| 142 | c | Being the last one on the late bus. | 나 혼자 남은 막차. | **keep** | *(Minor fare caveat; `boardRequired: false` keeps it fair.)* |
| 206 | c | Watching raindrops race down the glass. | 유리창을 타고 내려가는 빗방울 구경. | **keep** | — |
| 268 | c | The street before anyone is up. | 아직 아무도 없는 새벽 골목. | **keep** | — |
| 324 | c | The dent your head leaves in the pillow. | 낮잠 자고 일어난 베개의 움푹한 자리. | **fix** | EN `"The dent your head leaves"` is slightly clinical and misses the warm afternoon-nap mood of the KR. → EN: `"The warm hollow in the pillow after a nap."` / KR: `"낮잠 자고 일어난 베개의 움푹한 자리."` |
| 378 | c | A day with nothing written on it. | 아무 약속도 적히지 않은 하루. | **keep** | — |
| 438 | r | Fog so thick the end of the street is gone. | 골목 끝을 지워버린 안개. | **cut** | Exact KR duplicate of `draft-a` №617 (breaks joint `check.py`); №617 fits `sky` and `rar: c` better. |
| 492 | c | Sitting on the floor because that's where the sun is. | 햇볕을 따라 조금씩 옮겨 앉는 오후. | **keep** | — |
| 556 | c | The hour after everyone else has gone to bed. | 모두 잠든 뒤의 한 시간. | **cut** | Same late-night solitude moment as №86, but describes an abstract time span with no visual anchor. |
| 614 | c | One line, written slowly by hand. | 손으로 꾹꾹 눌러쓴 한 줄. | **keep** | — |
| 672 | c | The ceiling, on a morning with no alarm. | 알람 없는 아침의 천장. | **keep** | — |
| 738 | c | Taking the long way home on purpose. | 집 앞에서 일부러 한 바퀴 더. | **keep** | *(Close to `sample.json` №411; distinct enough as an end-of-day detour.)* |
| 826 | c | A cat that sits nearby and asks for nothing. | 말없이 곁에 와 앉은 고양이. | **keep** | — |
| 894 | c | A room where the only sound is a page turning. | 책장 넘기는 소리만 남은 방. | **keep** | — |

---

### 7. Firsts & Lasts (`first` — `draft-b.json`, 15 entries: 7 keep · 3 fix · 5 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 2 | s | The first sunrise of the new year. | 새해 첫 해돋이. | **keep** | — |
| 366 | s | The last page of the calendar. | 한 장 남은 달력. | **keep** | — |
| 998 | c | The last page of a long book. | 긴 책의 마지막 장. | **keep** | — |
| 94 | c | The time it finally works. | 수없이 안 되다가, 처음 된 순간. | **cut** | Too vague and abstract (`"it"` has no visual anchor — better suited to a user's custom entry). |
| 162 | c | The last inch of a pencil. | 끝까지 쓴 몽당연필. | **fix** | Uses US-only unit (`inch`), and wearing down a pencil takes months so `boardRequired: true` is unfair on boards. → EN: `"A pencil worn down to a stub."` / KR: `"끝까지 쓴 몽당연필."` (`boardRequired: false`). |
| 228 | r | A new leaf on the plant you almost gave up on. | 포기할 뻔한 화분에서 올라온 새잎. | **keep** | — |
| 290 | c | The first star out tonight. | 오늘 제일 먼저 뜬 별. | **cut** | Duplicate of `draft-a` №9, which has stronger KR wording, better family fit (`sky`), and a foundational number. |
| 342 | c | The last wave before the corner. | 모퉁이를 돌기 전, 마지막 손 인사. | **fix** | EN `"The last wave before the corner."` briefly reads ambiguous (`wave` = ocean vs hand). → EN: `"One last wave before turning the corner."` / KR: `"모퉁이를 돌기 전, 마지막 손인사."` |
| 426 | c | The first sign you can read in a new language. | 처음으로 읽힌 외국어 간판. | **cut** | Fails the yearly and no-travel-gate filters — most people aren't learning a new script or traveling abroad every year. |
| 534 | c | One last song before everyone goes home. | 헤어지기 전, 진짜 마지막 한 곡. | **keep** | — |
| 608 | c | The oldest photo on your phone. | 휴대폰 속 제일 오래된 사진. | **cut** | Not an observable real-world moment — it's a one-time camera-roll lookup rather than a recurring experience. |
| 684 | c | The last piece of the puzzle. | 마지막 퍼즐 한 조각. | **cut** | Tied to a purchased hobby item (jigsaw puzzles) that many people don't do yearly, and shouldn't be `boardRequired: true`. |
| 746 | c | The last of the sun, on the top floor only. | 맨 꼭대기 층에만 남은 햇빛. | **keep** | — |
| 838 | c | The first line crossed off a long list. | 긴 할 일 목록에 그은 첫 줄. | **fix** | KR `"그은 첫 줄"` reads like underlining rather than crossing off, and `"할 일 목록"` feels slightly translated. → EN: `"The first line crossed off a long list."` / KR: `"빼곡한 할 일 중 처음 지운 한 줄."` |
| 912 | c | The last day of a good pair of shoes. | 나를 여기까지 데려다준 신발의 마지막 날. | **keep** | — |

---

### 8. Everyday Magic (`magic` — `draft-b.json`, 15 entries: 8 keep · 1 fix · 6 cut)

| № | Rar | EN | KR | Verdict | Reason & suggested wording |
|---:|:---:|---|---|---|---|
| 22 | c | 11:11, by accident. | 우연히 본 11시 11분. | **cut** | Well-worn cliché, trivially faked by waiting, and visually reduces to a lock-screen screenshot. |
| 444 | r | A four-leaf clover. | 네잎클로버. | **fix** | Wording is spotless, but `№444` carries a strong bad-luck (`死`) connotation in Korean that clashes with a lucky clover. → EN: `"A four-leaf clover."` / KR: `"네잎클로버."` (re-number off `444`, e.g., `№474` or `№714`). |
| 72 | c | The bus that pulls up just as you do. | 정류장에 서자마자 온 버스. | **cut** | Overlaps `sample.json` №274 (green lights) and №136, involves transit fare, and is rushed to photograph while boarding. |
| 136 | c | The elevator, already waiting on your floor. | 마침 우리 층에 서 있는 엘리베이터. | **cut** | Visually dull (an elevator door) and repeats the zero-wait luck beat of `sample.json` №274. |
| 194 | c | A small rainbow thrown by a glass of water. | 물컵이 바닥에 그린 무지개. | **keep** | — |
| 256 | c | A cloud that is clearly a whale. | 누가 봐도 고래인 구름. | **cut** | Duplicate of `draft-a` №147; restricting to specifically a whale narrows yearly repeatability. |
| 402 | c | A heart shape nobody put there. | 아무도 그리지 않은 하트. | **keep** | — |
| 468 | r | A call from the person you were just thinking of. | 마침 생각하던 사람에게서 온 전화. | **cut** | Fails photographability — reduces to a call-log screenshot, and you're answering the phone in the moment. |
| 546 | c | The missing sock, back from wherever it went. | 어디선가 돌아온 양말 한 짝. | **keep** | — |
| 628 | c | A stranger's dog deciding you're a friend. | 처음 보는 강아지의 열렬한 환영. | **keep** | *(Wins over dog-owner-gated `draft-a` №463.)* |
| 716 | c | Your shadow, three times taller than you. | 키다리가 된 내 그림자. | **keep** | — |
| 782 | r | A ladybug choosing your sleeve. | 소매 끝에 내려앉은 무당벌레. | **keep** | — |
| 850 | c | Rain that stops just as you step outside. | 나서는 순간 뚝 그친 비. | **keep** | — |
| 904 | c | The second the streetlights all come on. | 가로등이 한꺼번에 켜지는 순간. | **keep** | — |
| 966 | c | A puddle with the whole sky in it. | 하늘을 통째로 담은 웅덩이. | **cut** | Exact duplicate of `draft-a` №289, which fits `sky` better and has smoother KR (`담긴` > `담은`). |

---

*Reviewed by `agy-2` (device: `desktop`, task: `T-20261218-08`, date: `2026-12-19`).*
