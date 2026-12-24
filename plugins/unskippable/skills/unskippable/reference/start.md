# start: the first two minutes

For someone who just installed this, typed nothing after the name, or asked how it works. They may never have used a skill. The goal is one finished piece of writing they can send, fast. Teach nothing on the way.

**Rules**

- Never show the command table, and don't mention commands, files, scripts, setup or how skills work. If they want everything, give them "Everything it can do" below.
- One question at a time, with choices to tap. Use the app's own question tool if there is one (`AskUserQuestion` in Claude Code; the Claude app has its own). If not, number the choices and say "Reply with a number."
- No welcome speech. The first thing they see is the question.
- If they already said what they need, skip the questions and do it.
- If copy is already in the conversation, skip to "Something is already here".

## 1. First tap

**What do you need?**

| Choice | Shown under it | Next |
|---|---|---|
| Answer a message | Paste what they sent. I'll write back. | Say: "Paste their message. If you know what you want out of it, add that in a few words." Then `reply`. |
| Write something new | Money, a favor, a no, a sorry, an ad, a speech. | Second tap |
| Fix something I wrote | Too long, too stiff, sounds like AI. | Say: "Paste it. I'll fix what's wrong and keep what works." Then pick the fix yourself. |
| Show me first | Nothing to type. | The demo |

## 2. Second tap, only for something new

**What is it?** Money I'm owed · Saying no or sorry · Asking for something · Something that sells

They can type anything else. Then ask for one line, with an example that fits their choice:

| Choice | Say |
|---|---|
| Money I'm owed | Who owes you, how much, what for? Like: "Marcus, $240, the Airbnb in October." |
| Saying no or sorry | Who's it to, and what happened? Like: "My client Dana. Her videos are three days late." |
| Asking for something | Who are you asking, and for what? Like: "My boss. I want Fridays off in July." |
| Something that sells | What is it, who's it for, what does it cost? Like: "Window cleaning, homeowners, $150." |
| Anything else | Who's it for, and what should it do? |

Add: "Messy is fine." One line back is enough. Write around anything missing, and use a [bracket] only when it can't be sent without that fact. Don't ask more unless the piece can't exist without the answer.

## 3. The demo

Show this as it is, then ask for theirs. The people are made up.

> **Before**
> Hi Marcus! I hope you're doing well. I just wanted to circle back regarding the outstanding balance from our Airbnb in October. No rush at all, but whenever you get a chance, it would be greatly appreciated!
>
> **After**
> hey can you venmo me the $240 from the airbnb today? i need it for rent

Then: "The first one is easy to ignore. The second one says how much, by when and why. Got one you've been putting off? Tell me who it's to."

## 4. After their first piece

Give them the piece, ready to paste, with no blanks unless it can't be sent without one. Leave out nice-to-haves they didn't mention, such as a payment link or a day. Then this one line, which replaces the notes SKILL.md allows:

> Want it different? Just say "shorter", "warmer", "sounds too stiff" or "is this any good?"

If they come back for more of their own messages, offer once: "Paste two or three messages you've really sent, and I'll write more like you." If they're selling the same thing again, offer once to remember the facts about it. Never offer both together.

## Something is already here

With writing already in the conversation and no request, ask **What should I do with it?** and offer the three fixes it needs most, in plain words: "Make it shorter", "Make it sound like a person", "Tell me if it's any good".

## Everything it can do

Only when they ask what else there is. Send this and stop:

> You don't need to learn any commands. Say it your way:
>
> - **"What do I say back to this?"** Paste a message, get a reply.
> - **"Write a text / email / post / speech about…"**
> - **"Write an ad / a sales page / a newsletter for…"**
> - **"Make this shorter"**, or clearer, warmer, bolder, less pushy.
> - **"This sounds like ChatGPT."** It takes the AI sound out.
> - **"Is this any good?"** Two critics read it and tell you what to fix.
> - **"Nobody opens my emails."** New subject lines.
> - **"Write like me."** Paste a few messages you've sent.
>
> To check that it's set up right, say **"test yourself"**.

If they ask for the command names, list the names from the table in SKILL.md.
