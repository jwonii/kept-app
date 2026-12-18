# Kept catalog format

Each UTF-8 JSON file contains an array of entry objects. Every field below is
required. The keys `n`, `en`, `kr`, `f`, and `rar` match the mockup.

| Field | Values |
| --- | --- |
| `n` | Integer from 1 to 999. Leave 1 and 500 unminted. Only the canonical pair “A total solar eclipse.” / “개기일식.” may use 999. |
| `en`, `kr` | Non-blank English and Korean display text. Write each to stand on its own. |
| `f` | `sky` (Sky & Nature), `love` (People & Love), `sense` (Senses), `food` (Food & Drink), `season` (Seasons), `quiet` (Solitude & Quiet), `first` (Firsts & Lasts), `magic` (Everyday Magic). |
| `rar` | `c` (common), `s` (seasonal), `r` (rare), `l` (legendary). |
| `seasonWindow` | `year-round`, `spring`, `summer`, `autumn`, or `winter`. Use local seasons for the entry's region or hemisphere. Use `year-round` when there is no fixed season, including events whose timing comes from a separate calendar. |
| `region` | Non-blank feasibility description. Use `global` when there is no location restriction, a country code for a country-specific entry, or a short location condition such as `Snow-prone areas`. |
| `dependency` | `none`, `weather`, or `astronomy` for the primary natural trigger. |
| `predictability` | `available` for routine opportunities, `scheduled` for dates known in advance, `forecastable` for opportunities that can be anticipated from local conditions, or `unpredictable` for chance encounters and uncertain timing. |
| `boardRequired` | JSON boolean. Use `true` when a board may require the entry once its local conditions and timing are met. Rare entries must be scheduled or forecastable to qualify. Legendary entries are always `false`. |

```json
[
  {
    "n": 941,
    "en": "The first fish-bread of winter.",
    "kr": "그 해 첫 붕어빵.",
    "f": "food",
    "rar": "s",
    "seasonWindow": "winter",
    "region": "KR",
    "dependency": "none",
    "predictability": "available",
    "boardRequired": true
  }
]
```

Run `python3 catalog/check.py catalog/sample.json` from the project root.
Pass drafts as additional arguments to check the whole set together. Numbers
and each language's text must be unique across the supplied files. Text
comparison ignores case, whitespace differences, and equivalent Unicode
composition. The checker prints counts by family and rarity and exits 1 if it
finds errors. Board selection still needs to evaluate local availability.

<!-- Format and sample metadata by codex-1, task T-20261218-03. -->
