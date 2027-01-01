# train: learn this person's taste, one round at a time

They judge real copy, you change the rules. The output is a better `~/.claude/unskippable/taste.md`, this user's own rules, not the drafts. Never save lessons inside the skill's folder: updates replace it.

## Run a round

1. **Read** [taste.md](taste.md), the user's own `~/.claude/unskippable/taste.md` if it exists, and [craft-floor.md](craft-floor.md). Then pull proven pieces for each kind you'll write: `python3 '<skill-dir>/scripts/proven.py' --type <kind> --find '<words from the brief>'`. Borrow the mechanism, never the wording.
2. **Write six short pieces** for six different made-up businesses: two emails, two hooks or ads, one offer, one free choice. Give each made-up business fixed facts and stay inside them. Aim each piece at one open question about their taste (how blunt, how long, how funny, how much proof, how hard the ask), so any answer teaches something. Run the checker on each.
3. **Show them** with three answers each (would send it, close, no) and a space for what's wrong. If the app can show a form, use one; otherwise number them in chat. Don't defend a piece or say which rule it used until they've judged it.
4. **Say back what you learned** as two to four plain rules, each tied to the piece it came from. Ask about a verdict only when two of them pull against each other.
5. **Rewrite every "close" and "no"** using the critique and show it again. A rule isn't learned until a rewrite passes.
6. **Record** it in `~/.claude/unskippable/taste.md`, creating it if needed. In the Claude app, saved files may not last past the chat: give them the new rules as text to paste into their personal preferences in Settings. Add each piece they'd send, word for word, to `~/.claude/unskippable/examples.md`, with one line on why it works. Keep about a dozen: when a better one of the same kind comes along, swap it in.

## Train from what already happened

Often better than new drafts, and it costs the user nothing. Use it when they've done real writing work with you before and are happy for you to look back through it.

1. **Collect** real jobs: the draft, what they said was wrong, what they accepted. Their exact words, never your summary of what they meant.
2. **Split them.** Write lessons from one part. Hold the rest back.
3. **Compare blind.** One fresh writer uses the skill as it was, another uses the new version, on the held-back jobs. A judge who knows neither picks first as the reader, then scores against the recorded verdicts.
4. **Expect to lose sometimes.** New rules often make copy correct and flat. If the old version wins, fix the rule, then test on new made-up businesses, since the held-back answers are now used up.
5. **Then save the verdicts** in their private library ([learn.md](learn.md)) so the judges in [team.md](team.md) can quote them. Saving them before the test gives away the answers.

## When a whole round fails

Stop rewording. Two failed rounds in a row usually mean the material is empty. Go back for real things that happened, use the rebuild practice in [greats.md](greats.md) on a piece that won, then write from the new material.

## Turn a critique into a rule

- Find the cause under the complaint. "Too salesy" might mean the ask came too early, the claims ran too big or the tone was wrong. Look at the line they pointed to and name what it did.
- Write rules someone else could follow: "Put the price before the ask", not "be more genuine".
- A critique with no verdict counts as a "no" unless it's mostly praise.
- One critique is a **guess**. The same point on a second piece, or a flat "never do this", makes it a **rule**. A later verdict that breaks a rule corrects it.
- Praise counts as much. Record what they'd send and why it worked.
- **One rule, one home.** Before saving a rule, search every playbook for a line that says the opposite. Where the skill's files are yours to change, fix that line in the same pass. Otherwise write the rule so it names what it overrides. Other files point to a rule by its number; they don't restate it. So never renumber a rule: add new ones at the end of their list.
- Keep their taste apart from the evidence. If they love something the tests say does badly, follow them and tell them once.

## Check that the skill learned it

After changing the rules, give the trap briefs in `tests/briefs.md` that fit what changed (or new ones like them) to fresh agents that haven't seen the training, with only the path to this skill. If one falls into its trap, fix the instruction that let it, not the draft. If agents aren't available, say this check was skipped.

## Next rounds

Test each guess on purpose with a new piece. Stop when they'd send five of six as written, two rounds running. Say so plainly when a round shows no progress.
