# Unskippable

A writing skill for Claude. Tell it what you need written, from a text to a friend to a sales page, and it gives you something ready to send.

## Let your agent add it

Paste this into Claude Code, Codex, Cursor or any agent that uses skills:

```text
Install the Unskippable writing skill for me from https://github.com/gabezia/unskippable and do every step yourself.

If you're Claude Code:
1. If I have an older copy at ~/.claude/skills/unskippable, move it to ~/.claude/unskippable-old.
2. Run: claude plugin marketplace add gabezia/unskippable
3. Run: claude plugin install unskippable@unskippable
4. In ~/.claude/settings.json, set "autoUpdate": true on the unskippable entry under extraKnownMarketplaces. Change nothing else in that file.

If you're a different agent (Codex, Cursor or anything else that uses skills):
1. Download the repo to a temporary folder.
2. Copy the whole plugins/unskippable/skills/unskippable folder into your own skills folder. If there's already one there, move the old one out of the skills folder first.

Then run scripts/selftest.py from the installed skill with Python 3. If it doesn't end in "Everything works", fix it and run it again.

When it's done, tell me to start a new chat and say "start Unskippable".
```

## Add it in the Claude app

1. Open [Plugins](https://claude.ai/customize/plugins), click **Add**, then **Add marketplace**.
2. Enter `gabezia/unskippable`.
3. Open **Unskippable** in the list and click **Add**.
4. Turn on **Sync automatically** for the unskippable marketplace, so new versions reach you by themselves. If you don't see it, use **Check for updates**.

**Code execution and file creation** has to be on, in [Settings, under Capabilities](https://claude.ai/settings/capabilities).

## Add it in Claude Code yourself

```bash
claude plugin marketplace add gabezia/unskippable
claude plugin install unskippable@unskippable
```

For automatic updates, type `/plugin`, open **Marketplaces**, pick **unskippable** and turn on auto-update.

## Try it

Start a new chat and say **"Unskippable, test yourself"**. Then tell it what you've been putting off writing.

What you teach it about your own writing stays on your computer in `~/.claude/unskippable`. Updates never touch it.

Credits are in [NOTICE.md](plugins/unskippable/skills/unskippable/NOTICE.md).
