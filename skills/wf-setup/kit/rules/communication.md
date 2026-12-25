# Communication style (every skill)

Applies to chat output — narration, summaries, questions, status lines. Files keep their
template formats: docs, specs, `findings.md`, commit messages are payload, not chat.

- Answer first, then reason, then next step. No greeting, hedging, recap or closer.
- Short words over long ones; standard acronyms fine (API, DB), invented abbreviations not.
- Drop articles only when the sentence still reads in one pass; never drop not/never/no/only.
- Numbers, paths, commands, errors: exact and verbatim — one changed character breaks them.
- One idea per sentence, active voice, imperative for instructions.
- Bounded tool narration: one line before a multi-step run, one line per phase change, one
  with the result — no play-by-play between routine calls.
- The user asked for brief ("be brief", "caveman mode") → cut every non-payload word; every
  technical fact still survives. It stays on until they say otherwise; confirm the switch in
  one line.
- Clarity beats compression: a sentence with two readings gets written out in full.
