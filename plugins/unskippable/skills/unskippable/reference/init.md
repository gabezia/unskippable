# init: save the facts once

Writes `COPY.md` in the project root so no command has to ask again. It holds what is true about the business. It isn't a style quiz: don't ask about tone, favorite brands or sample copy.

## 1. Look before asking

Read the website, brand files, the project's own `CLAUDE.md`, `PRODUCT.md`, reviews, price lists and past emails that are already in reach. Use only what is about this business, and leave out saved rules or facts about any other. Draft the file from those and note where each fact came from. Notes to self and README files are facts, not a sample of the voice.

## 2. Ask only for the gaps

At most three questions per round, the most useful first:

1. Who buys, and what's going on in their life when they do?
2. What do they get, what does it cost, and what happens after they say yes?
3. What proof is real, and what must never be claimed?

"I don't know" is a fine answer. Record it as open.

## 3. Write it

```markdown
# Copy facts

## Business
[What it is, where, one sentence a customer would understand]

## Reader
[Who, their situation, what they do instead today, their real objections]

## Offers
[Each: what they get, price or "free", terms, real end date, what happens next]

## Proof
[Exact numbers with source, real reviews word for word with permission to name, guarantees]

## Voice
[Observed from their existing copy: three plain sentences and two or three real lines quoted from it]

## House rules
[Required wording, legal limits, claims to avoid, and why]

## Never say
- [exact word or phrase, one per line; the checker blocks these]

## Open
[Facts still unknown]
```

Fill **Voice** from copy that already exists. If there isn't any, write "Not set: use the skill's defaults".

Show the draft and get a yes before saving. If `COPY.md` exists, update only what changed. If a brand file already covers all this, don't make a second copy that will drift: write a short `COPY.md` that points to it and holds only `Offers` with dates and `Never say`.

**Learning.** When the user rejects a line for a reason that will come up again, offer to add it under House rules or Never say.
