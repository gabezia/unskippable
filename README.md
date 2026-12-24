# Unskippable

A writing skill for Claude. Tell it what you need written, from a text to a friend to a sales page, and it gives you something ready to send.

## Add it in the Claude app

1. Open [Plugins](https://claude.ai/customize/plugins), click **Add**, then **Add marketplace**.
2. Enter `avekss/unskippable`.
3. Open **Unskippable** in the list and click **Add**.
4. Turn on **Sync automatically** for the unskippable marketplace, so new versions reach you by themselves. If you don't see it, use **Check for updates**.

**Code execution and file creation** has to be on, in [Settings, under Capabilities](https://claude.ai/settings/capabilities).

## Add it in Claude Code

```bash
claude plugin marketplace add avekss/unskippable
claude plugin install unskippable@unskippable
```

For automatic updates, type `/plugin`, open **Marketplaces**, pick **unskippable** and turn on auto-update.

## Try it

Start a new chat and say **"Unskippable, test yourself"**. Then tell it what you've been putting off writing.

What you teach it about your own writing stays on your computer in `~/.claude/unskippable`. Updates never touch it.

Credits are in [NOTICE.md](plugins/unskippable/skills/unskippable/NOTICE.md).
