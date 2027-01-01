# screen: words that share space with something else

For text that sits on, beside or inside a thing people are looking at: buttons, app and website text, error messages, notifications, video text and narration, slides, store and product listings, descriptions, forms, FAQs, instructions, prompts for an AI. Also for **any job that has no row anywhere in this skill**: use "A job nobody listed" below.

A letter gets read. Screen text gets glanced at, by someone in the middle of something else. So the first question is never "how do I say this?" It's "what does the screen already say without me?"

## 1. Stand where they're standing

Look at the real thing before writing: open the page, watch the clip, see the screenshot, run the app. If you can't, ask for a picture, or say what you're assuming. Then settle six things for yourself:

1. **What can they already see?** Never write it again. If the picture explains itself, the right amount of copy is one line, or none.
2. **What were they doing one second ago,** and what do they want to get back to?
3. **How long will they look?** A button gets half a second, a video line about two, a slide five, a listing ten.
4. **How much fits?** Characters, lines, seconds. Write to three quarters of the space.
5. **What do they do next,** and does this text make that obvious?
6. **What else is on this screen?** Two buttons with the same words, or one promise said three times, reads as a template.

Then see what this person has already kept and killed for the same kind of thing. Use the job's plain name (`button`, `video`, `listing`, `page`, `description`):

```
python3 '<skill-dir>/scripts/refs.py' find --situation '<job>' --medium '<job>'
```

An **avoid** entry is a verdict: don't hand back the same mistake in new words. A **mine** or **admire** entry shows the shape they like. Borrow the shape, never the words or facts, and never carry one business's rules into another's.

## 2. Say what it is, then make it stick

**First, [real.md](real.md).** Signs, errors, buttons, forms, notifications, slides, instructions and the top of a page name the thing in its usual word, in a normal sentence. No scene, no matched pair, no joke. In a blind game every staged line lost: "Stay asleep", "3 weeks until dinner in Madrid", "Sunday laundry starts with a 50-minute wait".

The points below about moments and pull are for ads, narration, video and listings, where someone has to choose to keep watching or reading.

- **Make them want the second line, and know what this is by the end of it.** Best is one line that does both: a picture of the thing doing its job ("a bouncer for your inbox"). Next best is a moment from their own life, with the thing named straight after. Worst is the plain label, "Here's a free app for X": correct, and nobody stays.
- **Test each line by swapping the product.** "It cuts. It bites. Fixed." fits any tool on earth. Replace a line like that with the actual thing it does, shown on one real example.
- **Clear is only half of it.** A correct list of features is easy to agree with and easy to scroll past. Give each feature a real, slightly funny or painful moment it handles: the landlord, the invoice, the email you're avoiding. If you can hear someone reading it off a box, it isn't done. Dry and specific beats loud. The moment can be an example, but it can't hint at something the product doesn't do.
- **Sound like a person, then check the rules.** This file is a list of mistakes, not a voice. A draft that breaks none of them and has no life in it has failed. Write it the way you'd tell a friend, and use the list only to fix it.
- **If it does five useful things, show the five,** each by name, each doing its job. One benefit and a mood undersells it. If they don't all fit, tell the user which one you'd drop.
- **When nobody knows the name, open on why to trust it:** the years, the trade, the result. Then what they'll get that they couldn't get elsewhere, and what it saves them from. A friendly summary of topics is too modest.
- **Don't say the quality, show it.** "Luxury", "premium" and "simple" are for the reader to decide. Fewer words and more space say it better.
- **What every rival also offers is not your headline.** Say it small. Lead with what's different about how you do it.

- **Aim at the person who'd buy, not at the joke.** Curiosity about what happens next brings in everybody. Name the buyer's own home, job or worry, and let the twist come after.
- **A catch in the brief isn't copy.** Extra costs, terms nobody has settled and visit counts go in your note to the user, not on a small card. Word the card so it never sounds included or promised when it isn't. Rule 2 in [taste.md](taste.md) decides on prices; anything that charges by itself still gets said.

## 3. By job

| Job | Write | Watch for |
|---|---|---|
| **Button or link** | a promise about the next screen, two to four words: "Call to book", "See the report", "Take the 5-question quiz". Ask only for what this visitor is ready to do | "Submit"; "Get started" that opens a quiz or a sign-up; "Learn more" when it could say about what. Two buttons side by side need different words and a clear first choice |
| **Section of a page** | one heading that makes the point; a line under it only if it adds something | a heading, a subhead, a paragraph and labels all saying one thing |
| **Error** | one message per cause, with the way out in the sentence or on the button, for the device they're on. Left blank: say what to enter ("Enter your dog's weight"). Entered wrong: say the rule ("Weight must be a number, like 32"). Keep what they typed. If one choice is much safer, say so and make it the main button. Check the message can really appear there | "please", "sorry", "invalid", blame, codes, "Oops!", "Something went wrong" with no next step |
| **Empty screen** | what will be here, and the one action that starts it | "No data"; anything they'll need later, since it vanishes once there's content |
| **Confirm** | what will happen, and whether it can be undone. The button repeats the verb: "Delete 3 files" | "Are you sure?" with Yes and No |
| **Loading, success** | what's being done, or what's done and what's next | jokes in something they'll see fifty times |
| **Form** | a plain label that stays visible, one example, and why you need anything personal | instructions hidden inside the box |
| **Phone notification** | the news, true for this person today, useful even if never opened. The action goes on a button | the app's name (the phone shows it); teasing; guilt; one "best" message on repeat, which wears out. For a habit app, write a set and say who each is true for |
| **Text alert or reminder** | who it's from, the news, the one thing to do. For a reminder, the exact true cost of not acting | "Please be considerate"; a vague version of a number you have |
| **Text on a video** | one thought per screen, on screen long enough to read twice. All of a short line at once if people might leave before the second half | repeating the narration word for word; covering a face or the product; the bottom and right edge, where the app's buttons sit |
| **Narration** | only what the picture can't do: name it, explain it, or say it's over. At most 2.3 words a second, so 30 seconds is 70 words and fewer is fine. Mark the silences. Count the words. Say it aloud first. What it is, then how to use it, then each thing it does while we see it, then the name | lines that only sound good written down; three fragments in a row |
| **A person talking to camera, selling** | a story they'd tell a friend, in the order it happened: what changed, what they saw, smelled or felt, what they wrongly blamed, who told them the truth, what they did, what it's like now. Then the ask, once, near the end. Loose, with half-finished thoughts left in | selling in the first line; trimming until it sounds written; the offer on screen before the story has earned it. An actor needs a visible label, and the result in the story must be one real customers report. Tell the user which details you made up for the scene |
| **End card** | the one thing to do, and the reason. Logo small | everything you couldn't fit earlier |
| **Slide** | the sentence you'd want repeated afterward, in two lines at most, then the one thing that proves it. About 20 words in all when someone's talking. Headlines alone tell the story | a topic as a title ("Market"); a long headline over small print; reading the slide aloud |
| **Chart or table** | the title says what it shows: "Sales doubled after the price cut" | naming the axes in the title |
| **Store or product listing** | a name that says what kind of thing it is, and what it does for them in the short line, since that may be all they see. Group features under what each does for the reader ("Easier on your eyes"), never under "Features" or "Settings". Then what it needs and what it doesn't do. End on the first thing to try. The first sentence and first picture carry the pitch, because stores hide the rest | keyword soup, "best" and "fastest", empty adjectives, hiding a limit they'll hit on day one |
| **One-line description** (newsletter, channel, app) | who it's from or what it is, what they get, what it saves them from | a list of topics; a name nobody knows |
| **FAQ** | the question as they'd ask it. The answer in the first three words | questions nobody asks; claiming more than is included |
| **Instructions** | what they'll have at the end, then one action a step: where, why, what to press, in the exact words on the screen. Do the math for them ("1 scoop in the morning, 1 at night"). "Optional:" goes first. Then how to tell it worked | "simply", "just", two actions in a step, a sum left for them to do |
| **Page title, search result** | the words they searched, then what's different, then the name | the company name first |
| **Prompt for an AI** | the job, who it's for, the limits with a reason for each, what a good answer looks like, three to five different examples. Long material first, the request last. Say what to do if something is missing | adjectives like "high quality"; rules with no reason; MUST and NEVER in capitals; one example, which every answer then copies |
| **Sign, label, menu, caption under a photo** | the fact they came for, or the one thing the picture can't show | describing the picture |

**Every line has to work alone.** Platforms cut, reorder and drop lines, so the key fact goes first and no line leans on another.

**Limits, checked on the platforms' own pages in December 2026:** Google search ad headline 30, description 90, and often only the first of each shows. App Store name and subtitle 30 each. Play Store name 30, short description 80. Chrome Web Store summary 132. YouTube title 100. Search results have no set limit, so put the key words in the first 60. A text message is 160 plain characters, but one emoji or curly quote makes it 70 and can double the cost. Not confirmed there: LinkedIn headline 220.

## 4. What was counted

| Won | Lost | Result |
|---|---|---|
| "If you needed an organ transplant, would you have one?", then the ask to help others | the plain ask | 3.2% signed up against 2.3%, over a million people |
| the same page in words only | the "thousands join" line with a stock photo of people | the photo fell below the plain ask, to 2.2% |
| a reminder with what a missed visit costs | the usual reminder | 8.4% missed it against 11.1% |
| the exact cost | a general line saying it costs money | 8.2% against 9.9% |
| a full-sentence claim on top of each slide | topic titles and bullets | half as many serious misunderstandings (the pictures changed too) |
| a 13-word profile | a 6-word profile | strangers trusted the host 19% more |
| the reminder they hadn't seen lately | the "best" one on repeat | more people came back |

The pattern: ask about the reader's own case, use the exact true number, and keep changing it. Each was one test in one setting, so copy the reasoning and not the words.

Sources: [organ donors](https://assets.publishing.service.gov.uk/media/5a75ae4fe5274a436829925f/Applying_Behavioural_Insights_to_Organ_Donation.pdf), [hospital reminders](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0137306), [slides](https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf), [host profiles](https://s.tech.cornell.edu/assets/papers/ma2017airbnb.pdf), [Duolingo](https://research.duolingo.com/papers/yancey.kdd20.pdf). For patterns to look up: [GOV.UK errors](https://design-system.service.gov.uk/components/error-message/), [Apple on writing](https://developer.apple.com/design/human-interface-guidelines/writing).

## 5. A job nobody listed

Don't say it isn't covered, and don't force it into the nearest sales playbook.

1. **Find the job.** Finish: "After seeing this, they ___." If you can't, ask that one question.
2. **Answer the six in section 1.**
3. **Look at two or three real ones,** if you can search. Note what every good one includes, what they all leave out, and any hard limit. Take the conventions people rely on. Leave the clichés.
4. **Pick the mode** in SKILL.md. It says how hard you may push.
5. **Write it at three lengths:** full, half, one line. Use the shortest that still does the job.
6. **Put it in place.** A mock-up, a screenshot or the real file. Words that look fine in a chat often fail at their real size.
7. When the user approves it, save it ([learn.md](learn.md)) so the next one starts from theirs.

## 6. Check

- Cover the words. What does the screen lose? If nothing, cut them.
- Cover everything but the words. Would a stranger know what this is?
- Is any fact here twice on the same screen?
- Hide every line but one. Does it still make sense? Try each.
- Read all the buttons and headings alone, in order. Do they make sense?
- Does it still fit with a long name, a big number, or in German?
- Is every claim true today, including what's free and what's included?

## Hand over

Lay it out the way it will appear: labeled by place, in reading order, with character counts or seconds where there's a limit. For a single line, up to three different ideas with your pick first. For a whole screen, page or video, one finished set. Name anything you'd remove from the screen; that is often the best edit.
