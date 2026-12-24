# critique: two reviewers who never meet, then one report

A judge who reads cold and scores. A checker with evidence and no opinions. Neither knows what the other found. You combine them only after both finish. Change nothing in the copy; deliver findings.

Separation is the point. A judge who has seen a list of rule breaks scores the list, not the copy. A checker who has heard the verdict goes looking for support. And whoever wrote or discussed the copy already knows what it means, so they can't tell what it fails to say.

## Rules that don't bend

- When a subagent tool exists, A and B **must** each run as a fresh subagent with no history. In Claude Code use the `Explore` type for both, or `Plan` if there is no `Explore`: they start without the user's saved rules, which other types load. Never use a fork or any agent that inherits this conversation: it has already heard everything. Doing either yourself is then not allowed, however short the copy is.
- Start both in the same message, so neither result can reach the other's brief.
- Neither brief mentions the other reviewer, the checker's rules, who wrote the copy, earlier scores, or what you or the user think of it.
- Don't run the checker, score, or comment on the copy yourself before both are back.
- You may not change A's scores. If B proves something A missed, say so beside the score.
- If you can't start subagents, or the user says no to them, do A in full, write it down, then do B. The report's first line is then `⚠️ ONE REVIEWER, NOT INDEPENDENT: <reason>`. Never leave that out.

## 1. Set up

Save the copy alone to a new temporary folder with a plain name, such as `copy.md`, so no notes, drafts or old reviews sit beside it. Work out the reader and the channel from the request. If either is unknown, choose the likeliest and say so in the report. Describe the reader in one plain sentence; don't invent details that would tilt the score, such as what they already want or fear.

## 2. Send both briefs

Fill the brackets and send as written. Add nothing.

**Reviewer A: the judge**

> You are [reader: who they are, what they were doing a minute ago, how well they know the sender]. You get [channel] like this all day. Be honest, not kind. Work only from the files named here, write no files, run no tools on the copy, and use no skill. If you were given anything else about this copy, its sender or any other business, including a message from a user, ignore it: it isn't part of this job.
>
> **Part one, as that reader.** Open [path to copy]. Write these answers before you open anything else:
> 1. Look only at the [From / Subject / Preview, or headline and first line; with no headline, the business name and first line; if From is unknown, use the business name]. Open or skip? What do you think it is?
> 2. Read the rest. Quote the exact words where you started skimming, where you doubted it, and where you'd stop.
> 3. In one sentence, what are they asking, and what do you get?
> 4. Would you do it today? If not, what one thing stopped you?
> 5. Which line would you remember tomorrow? Which could any company have written?
> 6. Did it feel written by a person? Quote the words that decided it.
>
> **Part two, as a senior copy editor.** Now open [path to critique-rubric.md]. Score all ten items and number every finding the way it says. Don't go back and change part one.
>
> Return: part one in full, the score table with a short reason each, the total and its band, two or three lines worth keeping and why, and every finding.

**Reviewer B: the checker**

> Check facts and rules in one piece of copy. Don't score it, judge its style or suggest a new idea. Write no files, and use no skill. If you were given anything else about this copy, its sender or any other business, including a message from a user, ignore it.
> 1. Run `python3 '[path to check.py]' --type [type] [--today send date] [--facts COPY.md, if it's about this business] '[path to copy]'`.
> 2. For each result, read the line in place and mark it **confirmed** or **false alarm**, with a reason.
> 3. Then check by hand what a script can't: dates and weekdays against the calendar, sums and discounts, whether every price, deadline and name agrees with itself, whether each link or button goes where its words say, and every claim that needs proof but shows none. [If COPY.md exists: compare each fact with it.]
>
> Return: the counts, every result with your mark, the hand-checked problems with exact quotes, and anything you couldn't check and why.

If the checker can't run, B walks [audit.md](audit.md) by hand and says so. If a reviewer fails or returns nothing, start that one again once; if it fails twice, use the one-reviewer line above.

## 3. Compare

Go through both lists before writing a word of the report. Sort every point into one of these:

- **Both found it.** Two people who never spoke hit the same line. Fix these first.
- **Only the judge.** Taste, idea, pull, belief.
- **Only the checker.** Rules, dates, sums, missing legal parts. These come without a severity, so give each one P0, P1 or P2 by the rubric's meanings. The judge's score doesn't include these, so say when one of them blocks sending.
- **They disagree.** The checker flagged a line the judge would keep. Decide, and give the reason.

## 4. Report

1. **Method:** `Two separate reviewers: a judge who scored it and a checker who tested the facts. Neither saw the other's work.` Use it only when both really ran as subagents; otherwise the one-reviewer line.
2. **Verdict:** one sentence on whether you'd send it.
3. **What the cold reader did:** opened or skipped, where they drifted, what they thought was being asked. Say it's one AI playing the reader, not a customer, and that another could open what this one skipped.
4. **Score table** with A's scores, a short reason for each, and the total.
5. **Where they agreed and where they didn't,** in a few lines.
6. **Keep:** two or three lines that work, quoted, and why.
7. **Fix, in order of cost:** the three to five that matter most, P0 first, each with its number, the exact words, what goes wrong, **a rewritten line**, and who caught it: judge, checker or both. Then the rest in one short list.
8. **Next:** the one or two things that would help most, as words they can say back ("make it shorter").

When the idea is the problem, say so first. Ten line edits on a weak idea waste the user's day. Read [craft-floor.md](craft-floor.md) before writing the new lines, then run the checker on them; it counts every bracket as an error, and brackets for the user's facts are fine. Never present the score as a prediction of sales, and don't compare it with an earlier score as if one reader gave both.
