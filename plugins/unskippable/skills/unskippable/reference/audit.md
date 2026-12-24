# audit: is it safe to send?

Mechanical and compliance check. No opinions about style. Suggest the smallest fix for each problem, and don't rewrite the piece unless asked. Say plainly that this isn't legal advice when a legal point matters.

## Run

`python3 '<skill-dir>/scripts/check.py' --type <type> '<file>'`, with `--today <send date>` when it's known, and `--facts COPY.md` when that file is about the same business. Then check by eye what a script can't.

## Facts

- Every number, date, price, name, quote and guarantee traces to something the user supplied. List any that don't.
- Quotes match the original word for word, with permission to use the name.
- Dates agree with their weekday, and the offer is still live on the day it will be sent.
- Prices and terms match the page it links to.

## Email

- From, subject and preview honest about what is inside; no false "Re:" or "Fwd:".
- Marketing (including to businesses, in the US): clear that it's promotional, a valid postal address, an obvious way to opt out that keeps working for 30 days and is honored within 10 business days, free, and in one step.
- Transactional: the transaction comes first and dominates. A promotional subject or a promotional top can make the whole email commercial.
- Gmail asks all senders for SPF or DKIM. Senders of 5,000 or more a day need SPF, DKIM and DMARC, one-click unsubscribe, and spam complaints kept under 0.3%, ideally under 0.1%. Copy can't show any of this, so list it as "confirm in your email tool".
- Merge tags have fallbacks. Every link has a destination. Nothing essential exists only in an image. Plain-text version reads properly.
- Very large HTML emails get clipped in Gmail at roughly 100 KB, which can hide the unsubscribe link.

Rules differ outside the US, and many places need consent first. Say so when recipients may be abroad.

## Ads and pages

- Claims about results, health, money or savings have evidence behind them.
- Conditions sit near the claim they limit, readable, not buried.
- Reviews are real, typical, and disclosed when paid or dramatized.
- The page keeps the ad's promise.

## Report

A table, blocking items first: **what**, **exact words**, **why it matters**, **fix**. End with one of: *Safe to send*, *Safe after these fixes*, or *Do not send*, then the list of things only the user can confirm. Use *Do not send* when something is false, misleading or can't be settled without the user, such as a price that contradicts itself. Use *Safe after these fixes* when every fix is mechanical and listed.
