# New work: find the angle before the draft

For selling copy, do steps 1, 2 and 5, and write the finished piece in the shape of [examples.md](examples.md). Steps 3 and 4 are only for `bolder`, for a user who asks for options or something unusual, and for newsletters.

Use for a whole new piece, or when the user wants a fresh take. Skip for edits, `subject`, `hook`, transactional messages, and any brief that already names its angle.

The first angle that comes to mind is the one every competitor's writer (and every model) had too. This step gets past it.

## 1. Settle the ground

Five lines, for yourself:

- **Reader:** who, and what they were doing one minute before this arrived.
- **Belief now → belief needed:** what they think today, and the one thing they must believe to act.
- **Best proof:** the strongest true thing available.
- **Real objection:** what they'd say to a friend, not to you.
- **The offer in one breath:** what they get, for how much, at what risk. If you wouldn't act on it yourself, words won't save it. Tell the user in one line and suggest a stronger version for them to confirm (a free first step, a guarantee, a bonus, a chore taken off their hands). Never write unconfirmed terms into the copy as fact.

How aware they are decides the opening. Knows you and the offer: lead with the offer. Knows the problem: lead with the problem, seen up close. Knows neither: lead with the result they'd get, or a surprising fact from their own life that makes the offer make sense. In every case they know what's being sold by line two.

## 2. Find the angle

Pull four to six proven pieces for this kind of copy ([proven.md](proven.md)) and note what made each work.

**Selling copy:** the angle is which benefit leads. List the seven biggest things the reader gets, or gets out of, using at least one mechanism from the proven pieces. Pick the one they'd feel most, even if it isn't the one the brief talks about most. Leave out scenes and stories about other people. Then go to step 5.

**Everything else:** an angle is a way in, not a topic: whose eyes, which moment, what tension. First write down the piece this category always runs and its obvious opposite. Those two are spent. Then list seven, strongest first, from at least three sources: the reader's day, the product's odd details, how it is made, what the reader does instead today, what people get wrong, a real customer's words, a number that surprises, the moment after it works.

## 3. Deal

```
python3 '<skill-dir>/scripts/deal.py'
```

It picks one of your seven by position and deals two outside forms from the catalog. Build the dealt one as a full contender, even if it wasn't your favorite: always choosing your own first idea is how every piece ends up the same. Apply each outside form to this product's real facts. Drop a form when it would break a rule in [taste.md](taste.md), need something untrue, or need something the user hasn't told you, then run `--reroll` and take one form from the new hand. If the dealt angle has the same problem, take the next one down your list. Keep your original number and the form that worked.

If the script can't run, take your fourth angle and two forms that feel wrong for the category.

## 4. Offer three

Show three: the dealt angle, the better of the two outside forms, and your own top pick if it is different (otherwise the other form). Write each as **real copy**, never a description:

> **1. The parking lot** · my pick
> **Subject:** You left before the good part
> First two or three lines, exactly as they would run.
> *Risk: one honest line.*

Say which you'd send and why, in one sentence. You may add one fact question if the answer would change the piece. Then stop and let them choose; the checker can wait for the full draft. "Bolder" deals stranger forms (`--register bolder`). "Safer" gives them the category standard, done properly, with no lecture.

**Don't stop when** the user said to just write it, asked for finished copy with a deadline, or nobody is there to answer. Choose the strongest, write the full piece, and mention the two others in one line. Two commands never stop here: `ad` delivers finished ads (three, unless they asked for one), and `sequence` picks one angle and writes the whole series.

## 5. Write it whole

Commit. If the angle is a letter from the night baker, the button and the P.S. are his too. Half-committed ideas read as gimmicks. Then return to the command's playbook for structure, run the checker, and deliver.
