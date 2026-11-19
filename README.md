# WinkLingo Movie English Resources — Free Cinema Anki Decks, ESL Worksheets & Corpus Sample

Open-access English immersion packs built from real films by [**WinkLingo**](https://winklingo.com/en/movie-quote-finder) (`1.8M+` searchable film clips · `3,354` ~4-minute interactive scene chapters · `18,957` movie monologues · `484,000+` YouTube clips).

---

## 1. Cinema Anki Decks (Native Actor Audio + 16:9 Film Stills)

All three shared decks feature `-16 LUFS` loudness-normalized MP3 film audio, crisp 16:9 movie stills, contextual nuance notes, and Light/Dark (`nightMode`) + AnkiMobile styling.

| Deck | Cards | Embedded Media | AnkiWeb Shared Deck | Direct `.apkg` Download |
| --- | --- | --- | --- | --- |
| **Top 100 Spoken Movie Idioms with Real Audio & Stills** (T0 EN) | `100` | `100` audio + `100` film stills (`3.43 MB`, `80` movies) | [`ankiweb.net/shared/info/302928483`](https://ankiweb.net/shared/info/302928483) | [Release v1.0.0 `.apkg`](https://github.com/nonacosa/winklingo-movie-english-resources/releases/download/v1.0.0/WinkLingo-Top-100-Movie-Idioms-Cinema-v2.apkg) |
| **Top 50 Movie Monologues for Shadowing (Audio + Scripts)** (T0 EN · A2–C1) | `50` | `50` continuous actor clips (avg `24.5s`) + `50` stills (`7.63 MB`, `50` movies) | [`ankiweb.net/shared/info/249091672`](https://ankiweb.net/shared/info/249091672) | [Release v1.0.0 `.apkg`](https://github.com/nonacosa/winklingo-movie-english-resources/releases/download/v1.0.0/WinkLingo-Top-50-Movie-Monologues-Shadowing.apkg) |
| **60 Movie Idioms for Workplace English (ZH/EN Audio)** (繁簡中文 + 職場口語) | `60` | `60` audio + `60` film stills (`2.15 MB`, `54` movies) | [`ankiweb.net/shared/info/343829283`](https://ankiweb.net/shared/info/343829283) | [Release v1.0.0 `.apkg`](https://github.com/nonacosa/winklingo-movie-english-resources/releases/download/v1.0.0/WinkLingo-60-Workplace-Spoken-Movie-Idioms-ZH.apkg) |

---

## 2. Printable ESL Classroom Worksheets (A4 · 2 Pages Each · PG / Classroom-Safe)

Designed for ESL teachers and self-study clubs (`CEFR B1–B2`). Every PDF includes a real film still, warm-up expressions, listening cloze activity from real dialogue, connected-speech blending notes, learner trap warnings, pair role-play prompts, Teacher Answer Key, and a **QR code** linking straight to the free interactive 4-minute film chapter (no student login required):

| Movie Scene Lesson | Level | Theme | PDF File | Free Interactive Chapter |
| --- | --- | --- | --- | --- |
| *Barbie* (2023) — *Barbie Rewrites the Doll Story* | `B2` | Culture & Narrative Satire | [`esl-worksheets/WinkLingo-ESL-Worksheet-01-Barbie-2023-B2-Storytelling.pdf`](./esl-worksheets/WinkLingo-ESL-Worksheet-01-Barbie-2023-B2-Storytelling.pdf) | [Play Free Scene](https://winklingo.com/en/insight/barbie-2023/from-dolls-to-women) |
| *Interstellar* (2014) — *Cooper Stumbles Into Secret NASA* | `B2` | Critical Thinking & Persuasion | [`esl-worksheets/WinkLingo-ESL-Worksheet-02-Interstellar-2014-B2-Persuasion.pdf`](./esl-worksheets/WinkLingo-ESL-Worksheet-02-Interstellar-2014-B2-Persuasion.pdf) | [Play Free Scene](https://winklingo.com/en/insight/interstellar-2014/the-hidden-mission) |
| *The Social Network* (2010) — *Winklevoss Twins Pitch Their Site* | `B2` | Startup Pitch & Workplace | [`esl-worksheets/WinkLingo-ESL-Worksheet-03-Social-Network-2010-B2-Pitch.pdf`](./esl-worksheets/WinkLingo-ESL-Worksheet-03-Social-Network-2010-B2-Pitch.pdf) | [Play Free Scene](https://winklingo.com/en/insight/the-social-network-2010/harvard-connection-pitch) |
| *Before Sunrise* (1995) — *Strangers Trade Stories on a Train* | `B1` | Natural Small Talk & Travel | [`esl-worksheets/WinkLingo-ESL-Worksheet-04-Before-Sunrise-1995-B1-SmallTalk.pdf`](./esl-worksheets/WinkLingo-ESL-Worksheet-04-Before-Sunrise-1995-B1-SmallTalk.pdf) | [Play Free Scene](https://winklingo.com/en/insight/before-sunrise-1995/train-meet) |
| *Uncle Frank* (2020) — *Bruce and Beth Meet at College* | `B1` | Campus & Polite Requests | [`esl-worksheets/WinkLingo-ESL-Worksheet-05-Uncle-Frank-2020-B1-PoliteRequests.pdf`](./esl-worksheets/WinkLingo-ESL-Worksheet-05-Uncle-Frank-2020-B1-PoliteRequests.pdf) | [Play Free Scene](https://winklingo.com/en/insight/uncle-frank-2020/campus-table-small-talk) |

---

## 3. 100-Movie 4-Minute Study Roadmaps (Notion / Sheets CSV)

Ready-to-import CSV study trackers covering **100 clean ~4-minute interactive chapters across 52 movies** (`A2–C1`), with CEFR levels, duration, scene setting, learning themes, and direct chapter links:

- **English**: [`roadmaps/WinkLingo-100-Movie-Chapters-Roadmap-EN.csv`](./roadmaps/WinkLingo-100-Movie-Chapters-Roadmap-EN.csv)
- **繁體中文 (TW)**: [`roadmaps/WinkLingo-100-Movie-Chapters-Roadmap-ZHTW.csv`](./roadmaps/WinkLingo-100-Movie-Chapters-Roadmap-ZHTW.csv)
- **简体中文**: [`roadmaps/WinkLingo-100-Movie-Chapters-Roadmap-ZH.csv`](./roadmaps/WinkLingo-100-Movie-Chapters-Roadmap-ZH.csv)

---

## 4. Open Corpus Sample: Top 500 Spoken Movie Idioms (`JSONL`)

[`data/winklingo-top-500-movie-idioms.jsonl`](./data/winklingo-top-500-movie-idioms.jsonl) (`500` entries, `CC-BY-4.0`) pairs attested spoken expressions with dictionary definitions, pragmatic nuance notes (`explain_en`), conversational usage (`usage_en`), learner pitfalls (`mistake_en`), synonyms, attested film line metadata, and direct clip URLs.

```python
import json

with open("data/winklingo-top-500-movie-idioms.jsonl") as f:
    rows = [json.loads(line) for line in f]

print(len(rows), rows[0]["phrase"], "->", rows[0]["winklingo_url"])
```

---

## Companion Free Web Tools on WinkLingo

- **Movie Quote Finder** (search 1.8M+ movie scenes by English phrase or plain-language intent in EN / 中文 / 繁中 / 日本語 / Español): [winklingo.com/en/movie-quote-finder](https://winklingo.com/en/movie-quote-finder)
- **Interactive 4-Min Film Chapters (`3,354` scenes)**: [winklingo.com/en/insight](https://winklingo.com/en/insight)
- **Movie Monologues Library (`18,957` monologues)**: [winklingo.com/en/insight/monologues](https://winklingo.com/en/insight/monologues)

## License

Curated study notes, PDF worksheets, roadmap tables, and dataset annotations are shared under [**CC BY 4.0**](./LICENSE). Short dialogue excerpts are referenced solely for non-commercial educational and linguistic research with direct links back to source film pages.
