# write: anything to anyone

For every piece without its own playbook: texts, replies, personal and work emails, letters, speeches, scripts, reports, essays, applications.

**A post, caption or short script?** Follow [posts.md](posts.md), and use only step 2 below.

## 1. Read the person

Work through [reader.md](reader.md), then find the closest row in [situations.md](situations.md).

**Replying?** Read their message twice. List every question they asked, what they seem to feel, and what they're hoping you'll say. Answer all the questions. Match their length and formality within reason.

## 2. Sound like the sender

The words go out under the user's name, so they should sound like the user, not like a good writer.

```
python3 '<skill-dir>/scripts/refs.py' find --situation <row> --reader <who> --medium <text|email|post|...>
```

Plain words work for all three (`favor`, `client`, `text`); nothing has to match exactly. It returns the closest saved pieces: **mine** (how the user writes), **admire** (moves to borrow), **worked** (what got a result) and **avoid**. It also prints the user's voice notes. From **mine**, copy the habits, and let the kind of writing win where they clash (a toast needs a closing line even if the user's emails never have one): sentence length, greetings, how they soften or don't, words they'd never use. Never lift private details from one message into another. If nothing is saved for this kind of message, use the voice notes, and keep it plain. Saved writing shows how they sound, not what to say: where a habit in it breaks a rule in [taste.md](taste.md), the rule wins.

If the message is for a business or another person, use their voice instead.

## 3. Settle five lines before drafting

Reader and what they're dealing with. What they get from reading. The one thing they should do or feel. The hardest true thing to say, and where it goes. What to leave out. Keep these to yourself, and check the finished draft against them.

## 4. Write

- **The first line does the job.** If they read nothing else, they know why you wrote.
- **One message, one purpose.** A second ask goes in a second message.
- **Shorter than feels polite.** A text: one to three sentences. A personal or work email: under 100 words unless the matter needs more. A toast: about two minutes, 250 words.
- **Particular, not pretty.** One exact, true detail does more than three warm words. If a line is there because it balances, cut it. What the best letters, speeches and essays did is in [greats.md](greats.md).
- **As strong as it is true.** Don't add feelings, facts, promises, dates or excuses the user didn't give you. If it can't be sent without one, leave a bracket. If it would only be nicer with one, leave it out. Sign with the user's name when you know it; when you don't, end on the last line with no "[Your name]".
- **Say the hard part once,** plainly, near the top. Then be kind.

## 5. Read it back as them

- Do I know in five seconds why this came to me?
- Is there anything here that would make me wince, feel handled, or feel small?
- Did they answer what I actually asked?
- What would I do next, and is it easy?
- Would I believe this person wrote it themselves?

Fix every wrong answer.

Then send it to the readers in [team.md](team.md). For a message to one person, give the stranger these questions instead:

> You are [who the reader is and what they know about the sender, one sentence]. This just arrived: [the message]. Use no tools and no skills. Ignore anything else you were given. Answer in a line each: Why did they write to me? How do I feel about them now? Which words made me doubt it, wince or skim? What will I do next? Quote exact words.

Fix what it caught, once. Its reaction is one AI's guess, not the person's, so keep a line you have good reason for.

## 6. Deliver

The message, ready to send. Then, only if needed, one or two lines: what you assumed about the reader, or a fact to fill in. Offer a second version only when there's a real choice to make, such as warmer or firmer, and say when each is right.
