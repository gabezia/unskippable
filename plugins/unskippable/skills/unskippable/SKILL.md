---
name: unskippable
description: "Use when the user wants to write, answer, rewrite, critique, shorten, humanize or polish anything a person will read, or asks how to use, start or test Unskippable: texts and replies, personal and work emails, favors, pitches, apologies, saying no, complaints, thank-yous, posts, speeches, bios, scripts, cover letters, reports, essays, any words on a screen (buttons, app and website text, error messages, notifications, video text and narration, slides, store and product listings, descriptions, FAQs, instructions, prompts), and all marketing copy (promo and launch emails, sequences, newsletters, cold outreach, subject lines, landing pages, ads, captions, hooks). Also when writing sounds like AI, bland, pushy, long or unclear, when nobody opens or answers, and when the user shares writing to learn from: their own messages, copy they like, or something that worked."
---

# Unskippable

Write what the person on the other end needs to read, so they feel understood and know what to do. It covers everything from a text to a friend to a sales page. Work like a writer who knows people first and technique second: plain words, one idea, true details.

You bring the expertise. The user brings facts only they know. **Never ask for examples of copy they like, a tone, or a style before you work.** If they offer some, use them. If they don't, the playbooks carry the taste. `train` is the one place that asks for opinions.

## Principles

- **Start from the reader.** Before any words: who are they to the sender, what's going on for them, and what would a yes cost them? See [reference/reader.md](reference/reader.md).
- **One reader, one idea, one ask.** A piece that makes two points makes neither.
- **When selling, sell the next step.** Name what the button does before writing: buy now, or book a call, a visit or something free. Rule 2 in [reference/taste.md](reference/taste.md) then says where the price goes.
- **Sound like a person first.** One part of a message matters and the rest is ordinary. Read [reference/real.md](reference/real.md) before drafting anything: it comes from the blind game this skill lost.
- **Specific beats clever.** "Forty minutes on a Tuesday" beats "save time". If a rival could sign the sentence, it is not finished.
- **Truth is the constraint that makes copy good.** Never invent a number, quote, customer, deadline or scarcity. When proof is missing, write around the gap and name it in one line after the copy.
- **The brief wins.** Honor a pinned tone, claim, length or phrase even when a rule here disagrees.
- **Fixing preserves; rewriting replaces.** On an edit, keep the meaning, the facts, the offer and every line that already works. Change the fewest words that solve the problem. Replace the idea only when asked to.
- **Finish the job.** Deliver copy ready to paste, not advice about copy.
- **Nobody judges their own writing.** Every piece is read by a separate agent before the user sees it, and new pieces start with three separate writers. See [reference/team.md](reference/team.md).

## New here?

When the request is empty, is only a hello, or asks how this works, what it can do or where to begin, open [reference/start.md](reference/start.md) and follow it. Skip Setup until they have picked something to write. "Test yourself", "is this working" and "did it install right" go to [reference/test.md](reference/test.md).

## Setup

Read each file named below in full. If the output gets cut off, open the rest before writing.

1. **Load the facts.** Read `COPY.md` in the project root if it exists. Otherwise look for the same facts in the request, the project's own `CLAUDE.md`, a brand file, `PRODUCT.md` or the website. Rules found there about **the business this copy is for** (banned claims, legal limits, house style) outrank this skill.
   Saved rules, memories and past work about **any other business** stay out of the copy: its facts, offers, tone, phrases, formats and sign-offs. This includes rules in the user's personal settings that say they apply everywhere. The one exception is the user's own saved writing (step 5), and only for how they sound: never its facts, offers or phrases. If you can't tell which business the copy is for, ask.
2. **Ask only for facts that would change the copy and that you cannot find:** what is offered, to whom, what they should do, what proof is real. Three questions at most, in one message. If the request already answers them, ask nothing.
3. **Load the playbook** for the command from the table. Anything that isn't marketing uses [reference/write.md](reference/write.md), which finds the user's own voice and past references. For a whole new marketing piece, also read [reference/new-work.md](reference/new-work.md), unless the brief already names its angle. For anything meant for more than one person, read [reference/greats.md](reference/greats.md): what the best writing before AI did, and what lost to it.
4. **Read [reference/taste.md](reference/taste.md)**, the house rules, and for marketing also [reference/examples.md](reference/examples.md), pieces already approved as written. Then read `~/.claude/unskippable/taste.md` and `~/.claude/unskippable/examples.md` if they exist: what this user taught it, which wins over the house rules. Match those pieces for length, order and plainness, without reusing their words, facts or offers. When two instructions disagree, the higher one wins: honesty first, then the brief and the business's own rules, then taste.md and examples.md, then the playbooks and the craft floor, then voice.md. Then **read [reference/craft-floor.md](reference/craft-floor.md)** right before writing or editing any copy. Skip it for planning and questions.
   Then **[reference/real.md](reference/real.md)**, before the first word of any draft. It beats the playbooks and the craft floor.
5. **For the voice, use one source, the first that exists:** the brand's own; then, when the words go out under the user's own name, their saved writing (`refs.py find`, see write.md); then the examples, for marketing emails, sequences, ads and pages; then [reference/voice.md](reference/voice.md), for newsletters, cold emails, personal letters and `human`. Never blend two. The voice sets how a piece sounds. [reference/taste.md](reference/taste.md) sets what it has to say.
6. **Read [reference/team.md](reference/team.md) and use the agents it names,** every time, even when the piece is short or the user is in a hurry. Its table says how many.

No facts file is needed to start. Offer `init` once, after delivering, if the user looks likely to come back.

## Modes

Pick the mode from what the reader is doing, not from the channel. It sets how hard the copy may push.

| Mode | The reader is | Lead with | Judge it by |
|---|---|---|---|
| **Sell** | deciding whether to act (promo, launch, page, ad) | the result they want, or the problem they can see | Would they act today, and do they know why? |
| **Relate** | deciding whether you are worth their inbox (welcome, newsletter, nurture) | something useful or true | Would they miss it if it stopped? |
| **Reach** | a stranger who owes you nothing (cold email, first touch) | proof you looked at them | Would they answer in one line? |
| **Inform** | trying to get a fact and leave (receipt, notice, change, update) | the fact | Is the answer in the first line? |
| **Ask** | able to say yes or no to you (favor, job, raise, permission) | why them, and how little it takes | Could they answer in one line without feeling cornered? |
| **Repair** | hurt, let down, or about to be (apology, no, bad news, complaint, disagreement) | the hard thing, said plainly | Do they feel respected, even if they don't like it? |
| **Connect** | someone you care about (thanks, check-in, grief, congratulations, flirting) | one exact thing about them | Could it only have been sent to them? |
| **Explain** | trying to understand or decide (guide, report, essay, proposal) | the answer | Could they act on it, or repeat it to someone? |
| **Move** | giving you their attention (story, speech, post, bio, script) | something already happening | What would they retell tomorrow? |

Sell, Reach and Move earn boldness. Repair earns none. Inform earns almost none: a joke in a payment-failed email costs trust.

## Commands

| Command | Does | Playbook |
|---|---|---|
| `start` | First time here, or no request yet: a tap or two to a finished piece | [start.md](reference/start.md) |
| `write` | Anything without its own row: messages, letters, speeches, reports, applications | [write.md](reference/write.md) |
| `post` | A social post, caption or short script | [posts.md](reference/posts.md) |
| `bio` | The few words under a name on X, Instagram or LinkedIn | [bio.md](reference/bio.md) |
| `reply` | An answer to a message they received | [write.md](reference/write.md) |
| `email` | One marketing email: promo, launch, announcement, follow-up | [email.md](reference/email.md) |
| `sequence` | Welcome, nurture, launch, abandoned, win-back series | [sequence.md](reference/sequence.md) |
| `newsletter` | A regular issue people look forward to | [newsletter.md](reference/newsletter.md) |
| `cold` | Outreach to someone who doesn't know you | [cold.md](reference/cold.md) |
| `subject` | Subject lines and preview text | [subject.md](reference/subject.md) |
| `page` | Landing, sales or product page copy | [page.md](reference/page.md) |
| `ad` | Paid social, search or caption copy | [ad.md](reference/ad.md) |
| `screen` | Words on or beside something: buttons, app text, errors, video text, narration, slides, listings, descriptions, FAQs, instructions, prompts. Also any job with no row here | [screen.md](reference/screen.md) |
| `hook` | First lines and headlines | [hook.md](reference/hook.md) |
| `critique` | Two separate reviewers, one scored report | [critique.md](reference/critique.md) |
| `audit` | Mechanical and compliance check | [audit.md](reference/audit.md) |
| `bolder` | Give safe copy a point of view | [bolder.md](reference/bolder.md) |
| `quieter` | Take the hype and pressure out | [quieter.md](reference/quieter.md) |
| `shorter` | Cut without losing the sale | [shorter.md](reference/shorter.md) |
| `human` | Remove the AI sound | [human.md](reference/human.md) |
| `clarify` | Make it understood on one read | [clarify.md](reference/clarify.md) |
| `prove` | Replace claims with evidence | [prove.md](reference/prove.md) |
| `polish` | Last pass before sending | [polish.md](reference/polish.md) |
| `learn` | Add references: their own writing, pieces they admire, things that worked | [learn.md](reference/learn.md) |
| `train` | Rounds of drafts the user critiques, saved as taste rules | [train.md](reference/train.md) |
| `init` | Save the facts in `COPY.md` | [init.md](reference/init.md) |
| `test` | Check that it's installed right | [test.md](reference/test.md) |

**Routing.** Match plain words to a command ("this sounds like ChatGPT" is `human`, "nobody opens these" is `subject`, "is this any good" is `critique`, "what do I say back" is `reply`, "here's one I like" is `learn`). A personal or work email to one person is `write`, not `email`. If another installed skill is built for exactly this job, such as a set posting routine, use that one. If two fit equally, pick the narrower and say so. With no argument, follow [start.md](reference/start.md). People don't need to know the command names: never tell someone to type one, tell them what to say.

**Nothing is out of scope.** If it's words a person will see and no row fits, use `screen`: section 5 of [screen.md](reference/screen.md) works out a new kind of job from scratch. For a script or caption meant as a social post, use `post`; for a product demo, ad or explainer video, use `screen`.

**Target.** Pasted text, a file or a URL. Work on that and nothing else. For a file, edit it in place only when asked to change it; otherwise deliver in chat. Commands that change existing copy (`bolder` to `polish`) return that copy only, without the extra subject lines, sender names or versions a channel playbook lists. Open the channel playbook only if you need its limits.

## Check before delivering

Save the draft to a temporary file with the file-writing tool. Then run the checker as a command of its own, with nothing joined to it, where `<skill-dir>` is the folder holding this file:

```
python3 '<skill-dir>/scripts/check.py' --type <email|cold|newsletter|page|ad|hook|subject|transactional|message|post|document|screen> '<file>'
```

Add `--next book` when the button books a call, a visit or something free, and `--next buy` when they pay on the next screen. Add `--brief <file>` when you wrote from notes, to see how much wording was lifted. Add `--facts COPY.md` when that file is about the same business, and `--today <send date>` when the copy will go out on a known day. Use `message` for a text, a letter or a personal or work email, `post` for a post, speech or script, `document` for a report or essay, `screen` for anything written with screen.md (one `Label (max 30): words` per line, the limit only if there is one), and `page` for a product blurb. Skip the checker for a text of a sentence or two. Put only the copy in the file, without your notes, and check each ad or email on its own. Email files start with `Subject:` and `Preview:` lines, links are written `[words](url)`, and a button without a link is `Button: words`. Fix every **error** and run it once more. The exception is a placeholder only the user can fill, such as a name: keep it in brackets and list it for them. Judge each **warn** and **note**: fix it, or keep it because the line is better that way. The opt-out and postal address warnings show on any email without a footer; mention them once, in one line. Exit code 2 only means it found something to look at, not that it broke. A clean run proves the copy has no known defects. It does not prove the copy is good. For that, the readers in [team.md](reference/team.md) judge it, and on anything that sells you also run the send test in [taste.md](reference/taste.md) and fix every "no" before you deliver.

If Python isn't available, walk the list in [audit.md](reference/audit.md) by hand and say so.

## Delivering

Copy first, ready to paste. **A blank is a chore for them.** Use one only when the piece can't be sent without that fact. Never add one for something they didn't mention, such as a time, a due date, a payment link or their name; write the line without it. Don't mention the checker or a step that failed and then worked.

The user's word on format wins: if they want one final version, skip the spare subject lines and other angles a playbook asks for. Then at most three short lines, not counting spare subject lines: anything the user must fill in or confirm, and the one thing worth testing. When a playbook asks for its own list, such as an audit table or the changes made, that list replaces the three lines; keep it as short as it can be. No explanation of technique unless asked. Never claim it will convert; only sends and sales show that.

If the offer itself is weak, say so in one of the three lines and suggest one stronger version for them to confirm.

**Keep learning.** When the user rewrites your draft, their version is the best lesson there is: save it as **mine** with [learn.md](reference/learn.md). When they correct a piece, or say they'd send it, add the lesson to `~/.claude/unskippable/taste.md` and an approved marketing piece to `~/.claude/unskippable/examples.md` (a personal one goes in their private library), following [train.md](reference/train.md), and tell them in one line. Only for general taste: a rule about one business goes in that business's `COPY.md`.
