# test: is it installed right?

For "test yourself", "is this working", or a new account or computer. It takes no input from them.

1. **Run the parts check:** `python3 '<skill-dir>/scripts/selftest.py'`. It changes nothing and needs no internet.
2. **Do one real job.** Rewrite this with [human.md](human.md), then run the checker on your version:
   > I hope this email finds you well! I wanted to reach out regarding the invoice. Please don't hesitate to let me know if you have any questions.

   They gave no other facts, so invent none.
3. **Report in plain words**, in this shape and no longer:

> **It's working.** (or: **Almost. One thing needs fixing.**)
>
> - Files: all there
> - Checker: catches bad writing, passes good writing
> - Writing: "[your rewrite]"
>
> Now try a real one. What have you been putting off writing?

Say only what you saw happen. If a line failed, say what it means for them and the one thing to do:

| What failed | What it means | What to do |
|---|---|---|
| A file is missing | The download is incomplete | Remove Unskippable and add it again |
| Python isn't there | Writing still works; the automatic check is done by hand | In the Claude app, turn on code execution in Settings, under Capabilities. On a computer, nothing is needed |
| Saving failed | It can't remember their style between chats | Everything else works. They can paste an old message whenever they want it to sound like them |
| The checker gave wrong answers | A file is damaged | Same as a missing file |
