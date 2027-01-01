# team: who writes and who judges

Every piece is read by someone who didn't write it before the user sees it. A writer knows what the words were meant to say, so they can't see what's missing. And one writer asked for ten versions writes the same one ten times.

## How many

| Piece | Who |
|---|---|
| A text, a quick reply, a receipt or notice, or a change to existing copy (`bolder` to `polish`) | You write or edit. **One stranger** reads it |
| Any other new piece: email, ad, post, bio, subject lines, hook, letter, speech, page, sequence, report | **Three writers, then two judges** |
| `critique` | Its own two reviewers, in [critique.md](critique.md) |
| `audit`, `learn`, `train`, `init`, `test`, planning and questions | Nobody extra |

Skip the agents only when the user says to skip them. "ASAP" isn't that. Before starting, tell the user in one line who is working on it.

**Which agents.** Fresh ones with no history. In Claude Code use `Explore`, or `Plan` if there is no `Explore`: they start without the user's saved rules about other work. Never a fork. If no agent tool exists, do the same steps yourself at the size the table gives, and tell the user in one line that nobody separate read it. A writer or judge started by this file never starts agents of its own.

## 1. One brief, in a file

For three writers and two judges. The quick tier goes straight to the stranger.

Save it in a new temporary folder. Everyone's work rests on it, so take care here.

- **The job:** what it is, the limit, what the reader should do or think.
- **The reader:** who they are, and what they saw one second before this.
- **Facts:** only true ones, each with where it came from, as loose notes and never finished sentences. Writers copy whatever you phrase well. List what's unknown, so nobody fills it in.
- **How the sender sounds:** up to ten real lines of theirs, word for word, each starting with `>`. If they told you the story or wrote a draft, paste that the same way. Those are their words: a draft may keep them, and the checker won't count them as lifted. With only the request to go on, use its lines. If it goes out under someone else's name, use that person's lines, never the user's.
- **Already seen:** versions the user has been shown, and what they said about each in their own words.

## 2. Three writers, in one message

**For a message to someone, or words on a sign, a screen or a slide, give no angles.** An angle makes every line perform. Send all three this instead, and ask for two versions each:

> You are [the sender], and you need to [say this to this person]. Read [path to brief] once and [path to real.md]. Then close the brief. Say it the way you'd really say it, in one go, and write down what came out. Leave out whatever you'd leave out. Don't polish it into copy. Fix only what's untrue, unclear or over the limit. Return the two you'd really send, and no commentary.

**For ads, posts, scripts, pages and other pieces that have to win attention,** give each a **different angle**, chosen from the facts: what it does for the reader, the strongest proof, the odd true detail, the sender's own opinion. Three angles, not three tones. For short pieces ask for three versions each. For a page, sequence, speech or report, ask each for the opening in full and an outline of the rest; the long piece gets written once an opening has won.

> You are writing [piece] for [sender]. Read [path to brief], [path to the channel playbook] and [path to craft-floor.md]. Use no skill, write no files, and ignore anything else you were given about the user or other businesses.
> Your angle: [angle]. Stay on it, because other writers have the others.
> Use only facts in the brief. Never invent one. Sound like the real lines in it. Don't repeat or lightly reword anything under "Already seen".
> Write at least ten privately, then return your best [three], exactly as they'd be pasted, with the fact each rests on. No commentary.

Drop anything untrue, over the limit, or that repeats another. **Check each claim at its source now:** a feature described on someone's site may not be in the product yet. Run the checker on the rest.

## 3. First the lineup, then two judges

**The lineup.** Mix the drafts in with at least as many real pieces of the same kind, written by people before 2022, all numbered the same way. Never use made-up samples as the real ones. If you can't get real ones, skip the lineup and say so.

> Some of these were written by people and some by AI. You don't know how many. For each: person or AI, how sure from 1 to 5, and the exact words that gave it away. Use no tools or skills, and ignore anything else you were given.

Use the words it quotes, not its verdict. A phrase it names goes, and the piece gets written again from scratch. **One pass, then stop.** Real pieces from an older time give themselves away by style ("i won't b able 2"), so anything clean looks like AI beside them: in one test even "I can't Saturday, sorry!!" was called AI. Pick real pieces as cleanly written as yours, and never tell the user a piece passed as proof that it's good.

**Then the judges, in one message.** They look for problems. They can't approve: in the first blind game an AI reader picked this skill on 8 of 12 needs, and the person playing picked it on none.

Number the survivors in mixed order, with no names, angles or favorites. **If something is being replaced, slip the current version in without saying so.** If the new ones don't beat it, the user should hear that.

**The stranger**

> You are [the reader, one sentence, and what you saw a second ago]. Read these in order: [the versions, with whatever else shows beside them]. Use no tools or skills, and ignore anything else you were given. For each, one line: what does this tell you, and what would you do next? Quote any word that made you doubt it, wince or skim. Then rank your top three, and name any you'd be embarrassed to see. "None of these" is a fine answer.

**The stand-in**

> You are standing in for one person and judging by their record, not your own taste. Read [path to taste.md], [path to the user's own ~/.claude/unskippable/taste.md, if it exists] and [path to a file with the output of refs.py find, plus what they said about earlier versions]. Then read these: [the versions]. Use no skill, and ignore anything else you were given. For each: keep or kill, with the exact past verdict it rests on, quoted. Where nothing in the record covers it, write "no record" instead of guessing. Then rank your top three.

## 4. Decide

- **Take one whole version.** Never stitch lines from two together: that's how copy ends up sounding like a committee.
- Both judges like it: it goes first. The stand-in kills it with a clear past no: drop it. They split, or the stand-in is only guessing from something close: you decide, and tell the user who disagreed. "Give me others" is not a no.
- Fix what they caught, in the fewest words. If that changes more than a few words, have one new stranger read it.
- Judges are AI guessing at people. Test readers have loved pieces the skill's author then killed. Never tell the user "the judges loved it" as a reason to like it.

**Quick tier:** send only the stranger, fix what it caught, deliver. If what it caught is a fact only the user has, don't invent it or leave a blank: name the one or two that matter most in the note under the piece.

## 5. Show and save

Short pieces people choose by eye (bio, hook, subject, post): up to three, each a different idea, your pick first with one reason. When you can, show them where they'll sit, such as on the profile: people change their minds once they see it in place. Everything else: one finished piece. If the current version won, say so.

When they pick, edit or reject one, save it with their reason ([learn.md](learn.md)): kept as **admire**, or **mine** if they rewrote it; rejected as **avoid**. The stand-in is only as good as this record.
