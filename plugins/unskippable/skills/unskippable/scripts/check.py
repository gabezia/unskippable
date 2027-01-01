#!/usr/bin/env python3
"""Unskippable copy checker. No AI, no network, standard library only.

  check.py --type email draft.md
  check.py --type email --facts COPY.md draft.md
  check.py --type ad --next book draft.md      (book: a call, visit or something free. buy: they pay on the next screen)
  cat draft.md | check.py --type ad -
  check.py --list-rules

Email drafts may start with "Subject:", "Preview:" and "From:" lines.
Waive a rule in a file with:  <!-- unskippable-disable rule-id: reason -->
Exit code: 0 nothing blocking or worth a warning, 2 errors or warnings, 1 could not run.
"""
import argparse
import datetime as dt
import html
import json
import re
import statistics
import sys
from pathlib import Path

TYPES = ["email", "cold", "newsletter", "page", "ad", "hook", "subject", "transactional", "message", "post", "document", "screen"]
MAIL = {"email", "cold", "newsletter", "subject", "transactional"}
COMMERCIAL = {"email", "cold", "newsletter"}
EVERYDAY = {"message", "post", "document", "screen"}   # not selling: texts, personal and work emails, letters, speeches, posts, reports, app and video text

RULES = {
    # id: (level, what it catches)
    "unfilled-placeholder": ("error", "Placeholder or filler text left in the copy"),
    "fake-reply": ("error", "Subject pretends to be a reply or forward"),
    "missing-subject": ("error", "Email has no subject line"),
    "banned-phrase": ("error", "Phrase listed under 'Never say' in the facts file"),
    "expired-date": ("error", "Deadline that has already passed"),
    "wrong-weekday": ("error", "Weekday and date that don't match"),
    "discount-math": ("warn", "Percentage off that doesn't match the two prices"),
    "ai-opener": ("warn", "Stock opening line"),
    "ai-phrase": ("warn", "Phrase that reads as machine-written"),
    "buzzword": ("warn", "Marketing word standing in for a fact"),
    "fake-contrast": ("warn", "'It's not X. It's Y.' construction"),
    "staccato-denial": ("warn", "'No X. No Y. Just Z.' construction"),
    "dash-overuse": ("warn", "Dashes doing the work of punctuation"),
    "number-not-in-facts": ("warn", "Number that does not appear in the facts file"),
    "unproven-superlative": ("warn", "Superlative or guarantee that needs proof"),
    "absolute-claim": ("warn", "Claim about every customer, or about the reader's own situation"),
    "subject-long": ("warn", "Subject likely to be cut off"),
    "subject-shouting": ("warn", "Capitals, stacked punctuation or emoji pile in the subject"),
    "missing-preview": ("warn", "Email has no preview text"),
    "preview-repeats-subject": ("warn", "Preview text says the subject again"),
    "competing-links": ("warn", "More than one destination"),
    "weak-cta": ("warn", "Link or button words that say nothing"),
    "too-long": ("warn", "Longer than this format usually holds attention"),
    "dense-paragraph": ("warn", "Paragraph too heavy for a phone"),
    "shouting": ("warn", "Exclamation marks or capitals used for energy"),
    "no-opt-out": ("warn", "Marketing email with no unsubscribe or opt-out"),
    "no-postal-address": ("warn", "Marketing email with no visible postal address"),
    "clipped-in-gmail": ("warn", "HTML large enough for Gmail to clip"),
    "non-apology": ("warn", "Apology that dodges the blame"),
    "guilt-trip": ("warn", "Words that make the reader feel nagged or scolded"),
    "price-before-call": ("warn", "Price in copy whose next step is a call, a visit or something free"),
    "repeats-headline": ("warn", "First line says the headline again"),
    "ends-on-cost": ("warn", "Last line before the button is about paying or cancelling"),
    "homework": ("warn", "Asks the reader to do a chore before they've said yes"),
    "story-opening": ("warn", "Selling copy that opens on somebody else's story"),
    "over-limit": ("error", "Screen text longer than the limit written beside its label"),
    "says-it-twice": ("warn", "Same words used in two places on one screen"),
    "dead-end": ("warn", "App message that doesn't say what happened or what to do"),
    "brief-echo": ("warn", "Too much of the brief's own wording (needs --brief)"),
    "matched-pair": ("warn", "Two clipped lines cut to match"),
    "me-first": ("note", "Talks about the sender more than the reader"),
    "long-sentence": ("note", "Sentence over 32 words"),
    "even-rhythm": ("note", "Sentences nearly all the same length"),
    "one-line-stack": ("note", "Run of one-line paragraphs"),
    "question-pile": ("note", "Several questions in a short piece"),
    "hard-to-read": ("note", "Reading level above about 9th grade"),
    "merge-tag": ("note", "Merge tag: confirm it has a fallback"),
}

BUZZ = r"""unlock(?:s|ing)?|elevat(?:e|es|ing)|supercharg(?:e|es|ed|ing)|seamless(?:ly)?|effortless(?:ly)?|game[- ]chang(?:er|ing)|
revolutioni[sz](?:e|es|ed|ing)|revolutionary|cutting[- ]edge|state[- ]of[- ]the[- ]art|next[- ]level|next[- ]generation|world[- ]class|
best[- ]in[- ]class|top[- ]notch|robust|leverag(?:e|es|ing)|empower(?:s|ing|ed)?|synerg(?:y|ies)|holistic|curated|streamlin(?:e|es|ed|ing)|
unparalleled|unmatched|innovative solutions?|turnkey|one[- ]stop shop|bespoke solutions?""".replace("\n", "")

OPENERS = [
    r"i hope (?:this|you|all)\b[^.!?\n]*(?:finds? you|well|great|week)", r"i wanted to (?:reach out|touch base)",
    r"(?:just|i'm|i am) (?:just )?(?:reaching out|checking in|following up|touching base)", r"in today['’]s [^.!?\n]{0,40}(?:world|landscape|market|age|economy)",
    r"in a world where", r"are you (?:tired|sick) of", r"what if (?:i told you|you could|there was)", r"imagine (?:a world|if you could)",
    r"we(?:['’]re| are) (?:excited|thrilled|proud|delighted) to", r"let['’]s face it", r"welcome to the [^.!?\n]{0,25}family",
    r"have you ever wondered", r"happy (?:mon|tues|wednes|thurs|fri)day",
]
PHRASES = [
    r"here['’]s the (?:thing|kicker|truth|deal)", r"the (?:best part|result|kicker|truth)\?", r"let that sink in", r"read that again",
    r"stop scrolling", r"nobody(?: is|['’]s) talking about", r"say goodbye to", r"say hello to", r"look no further", r"take (?:your|it) [^.!?\n]{0,30}to the next level",
    r"we get it\b", r"we(?:['’]ve| have) got you covered", r"at the end of the day", r"it['’]s that simple", r"and honestly\?", r"don['’]t miss out",
    r"whether you['’]re an? [^.!?\n]{3,50} or an? ", r"more than just an?\b", r"dive (?:in|into|deep)", r"your (?:trusted )?partner in", r"peace of mind",
    r"transform your", r"so you can focus on what matters", r"(?:for )?all (?:of )?your [a-z ]{2,20} needs", r"when it comes to",
]
SUPER = r"\b(?:the best|the ultimate|the leading|the fastest|the most trusted|number one|#1|guaranteed?|risk[- ]free|100% (?:safe|natural|effective)|proven to|clinically|doctor[- ]recommended)(?!\w)"
ABSOLUTE = r"\b(?:every (?:\w+ )?(?:home|house|business|homeowner|company|customer|parent|person)|all (?:homes|houses|businesses|homeowners)|everyone (?:knows|needs|has)|(?:yours|your (?:home|house)) (?:does |is |has it )?too|you(?:['’]re| are) (?:losing|wasting|overpaying)|your (?:home|site|website|business|team) (?:is|has) (?:losing|costing|unsafe|broken|failing|full of))\b"
WEAK_CTA = {"click here", "learn more", "read more", "submit", "here", "more info", "find out more", "discover more", "get started"}
OPT_OUT = r"unsubscribe|opt[- ]?out|email preferences|manage preferences|stop (?:these|receiving)|won['’]t (?:write|email|contact|follow up|reach out|bother you)|take you off|remove you"
ADDRESS = r"(?:\bP\.?\s?O\.?\s+box\s+\d+)|(?:\b\d{1,6}\s+(?:[NSEW]\.?\s+)?[A-Z][\w.]*(?:\s+[A-Z][\w.]*){0,3}\s+(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Hwy|Highway|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place|Pkwy|Suite|Ste|Sq|Square)\b)|\{\{?\s*(?:[\w.]*address[\w.]*)\s*\}?\}|\[(?:[^\]]*\baddress\b[^\]]*)\]"
MONEY = r"\$\s?\d[\d,]*(?:\.\d+)?"
SAVING = r"(?i)\b(?:off|save|saving|savings|back|refund\w*|drop|waive\w*|credit|free|instead of|discount)\b"
BOOKS = r"(?i)\b(?:book|call|visit|appointment|consult\w*|quote|estimate|tour|demo|free|trial)\b"
CHORE = (r"(?i)\b(?:(?:text|send|email|share|upload|take|snap)(?: us| me)? (?:a few |some |your |the |\d+ )*(?:photos?|pictures?|pics|measurements|documents|paperwork)"
         r"|fill (?:out|in) (?:a|the|our|this)\b|measure (?:your|the)|walk us through|complete (?:a|the|our) (?:form|survey|questionnaire))")
NON_APOLOGY = r"(?i)\b(?:sorry|apologi[sz]e|apologies) (?:if\b|(?:that )?you (?:feel|felt|were offended|took)|for any (?:inconvenience|confusion|misunderstanding))[^.!?\n]{0,40}"
GUILT = (r"(?i)\b(?:(?:as|like) (?:i|we) (?:already )?(?:said|mentioned|stated)(?: before| already)?|per my (?:last|previous)|i(?:['’]ve| have)(?: still)?(?: not|n['’]t) heard (?:back|from you)"
         r"|(?:did|have) you (?:even )?(?:see|seen|read|get) my (?:last )?(?:email|message|text)|i guess you(?:['’]re| are)?|after (?:all|everything) i(?:['’]ve| have) done|i shouldn['’]t have to)\b")
STORY = r"(?:He|She|His|Her|They|When I|Years ago|One day|Last (?:week|month|year),? (?:a|my|one))\b"
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
MONTHS = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}


def strip_html(t):
    t = re.sub(r"(?is)<(script|style|head|title)\b.*?</\1>", " ", t)
    t = re.sub(r'(?is)<a\b[^>]*?href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',
               lambda m: "[" + re.sub(r"<[^>]+>", "", m.group(2)).strip() + "](" + m.group(1) + ")", t)
    t = re.sub(r"(?i)<br\s*/?>", "\n", t)
    t = re.sub(r"(?i)</(p|div|h[1-6]|li|tr|table|section)>", "\n\n", t)
    return html.unescape(re.sub(r"<[^>]+>", "", t))


def parse(raw, kind):
    waived = set(re.findall(r"unskippable-disable\s+([a-z-]+)", raw))
    is_html = bool(re.search(r"(?i)<(html|body|table|div|p)\b", raw))
    text = re.sub(r"(?s)<!--.*?-->", "", raw)
    if is_html:
        text = strip_html(text)
    text = text.replace("\r\n", "\n")
    fields, lines, offset = {}, text.split("\n"), 0
    if kind in MAIL or kind == "message":
        for i, line in enumerate(lines):
            m = re.match(r"^\W{0,4}(subject|preview(?: text)?|preheader|from)\W{0,3}:\W{0,3}\s*(.*?)\s*\**\s*$", line, re.I)
            if m:
                key = m.group(1).lower()
                fields.setdefault("preview" if key.startswith("pre") else key, m.group(2))
                offset = i + 1
            elif line.strip() and line.strip() not in ("---", "```"):
                break
    if kind == "subject" and "subject" not in fields:
        first = next((l.strip() for l in lines if l.strip()), "")
        fields["subject"], offset = first, len(lines)
    return fields, "\n".join(lines[offset:]).strip(), waived, is_html


def words(t):
    return re.findall(r"[A-Za-z0-9$%][\w'’$%.,-]*", t)


def visible(t):
    """Body copy as read: links become their words, list and heading marks go."""
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"https?://\S+", "", t)
    return re.sub(r"(?m)^\s*(?:#{1,6}|>|[-*+]|\d+[.)])\s+", "", t).replace("**", "").replace("__", "")


def main_copy(body):
    """Leave the legal footer out of style and length checks."""
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if re.fullmatch(r"\s*(?:-{3,}|\*{3,})\s*", line) and re.search(r"(?i)unsubscribe|opt[- ]?out|preferences", "\n".join(lines[i + 1:i + 8])):
            return "\n".join(lines[:i])
    return body


SHORT = re.compile(r"(?i)(?:^|[\s(])(?:[a-z]|(?:[a-z]\.)+[a-z]|mr|mrs|ms|dr|st|vs|etc|approx|no|inc|ltd|min|hrs?)\.$")


def sentences(t):
    """Splits before a capital, and before a lowercase word too, for people who never use capitals."""
    out = []
    for block in re.split(r"\n+", t):
        parts = []
        for s in re.split(r"(?<=[.!?])[\"'”’)]*\s+(?=[\"'“‘(]?[A-Z0-9$])", block):
            start = 0
            for m in re.finditer(r"(?<=[^.\s][.!?])\s+(?=[a-z])", s):
                if not SHORT.search(s[start:m.start()]):      # not after "e.g." or "p.m."
                    parts.append(s[start:m.start()])
                    start = m.end()
            parts.append(s[start:])
        out += [s.strip() for s in parts if len(words(s)) > 0]
    return out


def brief_runs(brief):
    """Three-word runs from the notes. Lines starting with > and anything in quotes are somebody's real words, free to keep."""
    def runs(t):
        w = words(t.lower())
        return {tuple(x.strip(".,") for x in w[i:i + 3]) for i in range(len(w) - 2)}
    own = re.findall(r"(?m)^\s*>\s?(.*)$", brief)
    notes = re.sub(r"(?m)^\s*>.*$", "", brief)
    said = re.findall(r"[\"“]([^\"“”\n]+)[\"”]", notes)
    return runs(notes) - runs("\n".join(own)).union(*(runs(s) for s in said))


def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def parse_never(facts):
    m = re.search(r"(?ims)^#+\s*never say\s*$(.*?)(?=^#|\Z)", facts)
    return [x.strip().strip('"“”') for x in re.findall(r"(?m)^\s*[-*]\s+(.+?)\s*$", m.group(1))
            if not x.strip().startswith("[")] if m else []


def norm_number(n):
    return n.replace(",", "").rstrip(".").lstrip("$").rstrip("%")


def check(raw, kind, facts=None, today=None, step=None, brief=None):
    today = today or dt.date.today()
    fields, body, waived, is_html = parse(raw, kind)
    found = []

    def add(rule, detail, quote=""):
        if rule not in waived:
            q = " ".join(quote.split())
            found.append({"rule": rule, "level": RULES[rule][0], "detail": detail, "quote": q[:140]})

    subject, preview = fields.get("subject", ""), fields.get("preview", "")
    main = main_copy(body)
    text = visible(main)
    everything = "\n\n".join(x for x in (subject, preview, text) if x)
    n = len(words(text))

    # Placeholders and merge tags
    for m in re.finditer(r"\bTK\b|\bTBD\b|lorem ipsum|\bX{2,}\b|\$X\b|\[(?!\s*\])([^\]\n]{2,200})\](?!\()", "\n".join([subject, preview, body])):
        if re.search(r"(?i)unsubscribe", m.group(0)):
            continue
        if re.match(r"(?i)\[(?:button|cta|link|image|photo|headline|logo)\b", m.group(0)):
            continue
        add("unfilled-placeholder", "Must be filled before sending. If only the user can fill it, tell them.", m.group(0))
    for m in re.finditer(r"\{\{?[^{}\n]{2,60}\}?\}|\*\|[A-Z_]+\|\*|%[A-Z_]{3,}%", "\n".join([subject, preview, main])):
        if not re.search(r"(?i)default|fallback|\|\s*['\"]|address|unsub", m.group(0)):
            add("merge-tag", "Make sure your email tool has a fallback for this.", m.group(0))

    # Email envelope
    if kind in MAIL:
        if not subject:
            add("missing-subject", "Add a 'Subject:' line at the top.")
        else:
            if re.match(r"(?i)\s*(re|fwd?)\s*:", subject):
                add("fake-reply", "Only a real reply or forward may start this way.", subject)
            if len(subject) > 50:
                add("subject-long", f"{len(subject)} characters. Phones often cut off past 35 to 40, so put the key words first.", subject)
            caps = [w for w in re.findall(r"\b[A-Z]{4,}\b", subject)]
            if len(caps) >= 2 or re.search(r"[!?]{2,}", subject) or len(EMOJI.findall(subject)) > 1:
                add("subject-shouting", "Say it in normal type.", subject)
        if kind != "subject" or preview:
            if not preview and kind != "cold":
                add("missing-preview", "Without it, the inbox shows whatever text comes first.")
        if subject and preview:
            stop = set("the a an to of in on for and or your you is it with this that at be are we our".split())
            a = {w.lower().strip(".,") for w in words(subject)} - stop
            b = {w.lower().strip(".,") for w in words(preview)} - stop
            if a and len(a & b) / len(a) >= 0.6:
                add("preview-repeats-subject", "Use the space to add something new.", preview)
    if kind in COMMERCIAL and body:
        if not re.search(OPT_OUT, body, re.I):
            add("no-opt-out", "US law requires a clear way to opt out. Ignore if your email tool adds it.")
        if not re.search(ADDRESS, body):
            add("no-postal-address", "US law requires a valid postal address. Ignore if your email tool adds it.")
    if is_html and kind in MAIL and len(raw.encode("utf-8")) > 100_000:
        add("clipped-in-gmail", f"{len(raw.encode('utf-8')) // 1000} KB. Gmail clips at roughly 100 KB.")

    # Machine-written and empty language
    head = " ".join(words(text)[:45])
    opening = text[: max(260, len(head))]
    for p in OPENERS:
        m = re.search(p, opening, re.I)
        if m:
            add("ai-opener", "Start with the next real sentence instead.", m.group(0))
    for p in PHRASES:
        for m in re.finditer(p, everything, re.I):
            add("ai-phrase", "Say the specific thing.", m.group(0))
    for m in re.finditer(rf"\b(?:{BUZZ})\b", everything, re.I):
        add("buzzword", "Replace with what actually happens.", m.group(0))
    contrast = (r"(?:\b(?:it|this|that|we|they)(?:['’]s| is|['’]re| are)?\s*(?:not|isn['’]t|aren['’]t)|\bnot)\s+(?:just |only |merely )?(?:an?|the|about|your)?\s*[^.!?;\n]{2,45}"
                r"(?:[.;,]|\s[—–-])\s*(?:it|this|that|we|they)(?:['’]s|['’]re| is| are)\b")
    for m in re.finditer(contrast, everything, re.I):
        add("fake-contrast", "Say what it is, once.", m.group(0))
    for m in re.finditer(r"\bNot an? [^.!?\n]{2,40}\.\s+An? [^.!?\n]{2,40}\.", everything):
        add("fake-contrast", "Say what it is, once.", m.group(0))
    for m in re.finditer(r"\bNo [^.!?\n,]{2,30}[.,]\s+[Nn]o [^.!?\n,]{2,30}[.,]\s+(?:[Nn]o|[Jj]ust|[Oo]nly)\b[^.!?\n]{0,30}", everything):
        add("staccato-denial", "Pick the one denial that matters and make it a sentence.", m.group(0))
    for m in re.finditer(NON_APOLOGY, everything):
        add("non-apology", "Say what you did, then what you'll do about it.", m.group(0))
    for m in re.finditer(GUILT, everything):
        add("guilt-trip", "Say what you need now, without the history.", m.group(0))
    dashes = len(re.findall(r"—|\s–\s|\s--\s", everything))
    if dashes >= 3 and dashes / max(n, 1) > 0.01:
        add("dash-overuse", f"{dashes} dashes in {n} words. Use commas and full stops.")

    # Truth
    for m in re.finditer(SUPER, everything, re.I) if kind not in EVERYDAY else ():
        before = everything[max(0, m.start() - 12):m.start()].lower()
        if not re.search(r"\b(?:no|not|isn['’]t|never)\s*$", before):
            add("unproven-superlative", "Put the proof beside it or cut it.", m.group(0))
    for m in re.finditer(ABSOLUTE, everything, re.I) if kind not in EVERYDAY else ():
        add("absolute-claim", "You can't know this about everyone. Try 'most', or ask.", m.group(0))
    pat = (r"(?i)\b(?:ends?|until|till|through|thru|by|before|expires?|closes?|deadline)\b[^.!?\n]{0,25}?\b"
           r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})")
    for m in re.finditer(pat, everything):
        try:
            if dt.date(int(m.group(3)), MONTHS[m.group(1).lower()], int(m.group(2))) < today:
                add("expired-date", f"This is before {today.isoformat()}.", m.group(0))
        except ValueError:
            add("expired-date", "This date doesn't exist.", m.group(0))
    days = "mon tue wed thu fri sat sun".split()
    for m in re.finditer(r"(?i)\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?,?\s+(?:the\s+)?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?(?:,?\s+(\d{4}))?\b", everything):
        try:
            month, day = MONTHS[m.group(2).lower()], int(m.group(3))
            if m.group(4):
                date = dt.date(int(m.group(4)), month, day)
            else:   # no year: trust the nearest one within 45 days; further off it may mean last year or next, so both must be wrong
                near = sorted((dt.date(y, month, day) for y in (today.year - 1, today.year, today.year + 1)), key=lambda d: abs(d - today))[:2]
                date = near[0]
                away = abs((date - today).days)
                if away > 120 or (away > 45 and days.index(m.group(1).lower()) in {d.weekday() for d in near}):
                    continue
        except ValueError:
            continue
        if days.index(m.group(1).lower()) != date.weekday():
            add("wrong-weekday", f"{date.isoformat()} is a {date.strftime('%A')}.", m.group(0))
    off = {float(x) for x in re.findall(r"(?i)\b(\d{1,2}(?:\.\d+)?)\s?% (?:off|discount|less)", everything)} | {float(x) for x in re.findall(r"(?i)\bsave (?:up to )?(\d{1,2}(?:\.\d+)?)\s?%", everything)}
    money = {float(x.replace(",", "")) for x in re.findall(r"\$(\d[\d,]*(?:\.\d{2})?)", everything)}
    if len(off) == 1 and len(money) == 2:   # one discount and two prices, so it's clear which belong together
        pct, low, high = off.pop(), min(money), max(money)
        want = high * (1 - pct / 100)
        if abs(want - low) > max(1, high * 0.01) and abs(high - low - high * pct / 100) > 1:
            add("discount-math", f"{pct:g}% off ${high:g} is ${want:.2f}.".replace(".00.", "."), f"${high:g}, ${low:g}, {pct:g}%")
    if facts:
        for phrase in parse_never(facts):
            for m in re.finditer(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", everything, re.I):
                add("banned-phrase", "Listed under 'Never say'.", m.group(0))
        num = r"\$?\d[\d,]*(?:\.\d+)?%?"
        known = {norm_number(x) for x in re.findall(num, facts)}
        seen = set()
        for m in re.finditer(r"(?<![\w.])" + num, everything):
            v = norm_number(m.group(0))
            big = m.group(0)[0] == "$" or m.group(0)[-1] == "%" or (v.replace(".", "").isdigit() and float(v) >= 4)
            if big and v not in known and v not in seen:
                seen.add(v)
                add("number-not-in-facts", "Confirm it, then add it to the facts file.",
                    everything[max(0, m.start() - 25):m.end() + 25])

    # The ask
    links = re.findall(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)[^)]*\)", main)
    dest = {re.sub(r"[?#].*$", "", u).rstrip("/").lower() for _, u in links
            if not re.search(r"(?i)unsub|preferences|privacy|terms|^tel:|^mailto:", u)}
    limit = 4 if kind == "newsletter" else 1
    if kind in {"email", "cold", "ad", "newsletter"} and len(dest) > limit:
        add("competing-links", f"{len(dest)} different destinations. Keep the one that matters.", ", ".join(sorted(dest)))
    buttons = [t for t, _ in links] + re.findall(r"(?im)^\W*(?:button|cta)\W*:\W*(.+?)\W*$", main)
    for t in buttons:
        if t.strip(" *→>.!").lower() in WEAK_CTA:
            add("weak-cta", "Say what they get.", t)

    # Sounds written, not said
    if brief:
        w = [x.strip(".,") for x in words(everything.lower())]
        runs = brief_runs(brief)
        lifted = {j for i in range(len(w) - 2) if tuple(w[i:i + 3]) in runs for j in (i, i + 1, i + 2)}
        if len(w) >= 8 and len(lifted) / len(w) > .3:
            add("brief-echo", f"{len(lifted) / len(w):.0%} of the words come straight from the notes. Put them away and say it. If they're the sender's own words, start those lines in the brief with > and keep them.")
    if kind in {"message", "transactional", "screen"}:
        for line in main.split("\n"):
            line = re.sub(r"^\W*[^:\n]{1,60}:\**[ \t]+", "", line) if kind == "screen" else line
            parts = re.findall(r"[^.!?]+[.!?]", line)
            for x, y in zip(parts, parts[1:]):
                if 2 <= len(words(x)) <= 4 and len(words(x)) == len(words(y)) and x[-1] == y[-1]:
                    add("matched-pair", "Say it as one ordinary sentence.", x + y)

    # Screen text: one "Label (max 30): words" per line
    if kind == "screen":
        said = {}
        for m in re.finditer(r"(?m)^\W*([^:\n]{1,60}?)\s*(?:\((?:max )?(\d+)\))?\s*:\**[ \t]+(\S.*?)\s*$", main):
            label, cap, line = m.group(1).strip(" *"), m.group(2), m.group(3).strip(" *")
            if cap and len(line) > int(cap):
                add("over-limit", f"{label}: {len(line)} characters, limit {cap}.", line)
            key = " ".join(words(line.lower()))
            if len(words(line)) >= 2 and key in said and said[key] != label:
                add("says-it-twice", f"Both {said[key]} and {label}.", line)
            said.setdefault(key, label)
        for m in re.finditer(r"(?i)\b(?:oops|whoops|uh[- ]oh|something went wrong|an (?:unknown |unexpected )?error (?:has )?occurred|are you sure\?|no data(?: available)?\b|invalid input)", main):
            add("dead-end", "Say what happened and the way out, or what the button will do.", m.group(0))

    # The next step decides what belongs in the copy
    if kind in {"email", "ad", "page"}:
        lines = [l.strip() for l in main.split("\n") if l.strip()]
        head = next((re.sub(r"(?i)^\W*(?:headline\W*:\W*|#+\s+)", "", l) for l in lines[:1] if re.match(r"(?i)^\W*headline\W*:|^#+\s", l)), "")
        button_line = r"(?i)^\W*(?:button|cta)\W*:|^\[[^\]]+\]\([^)]+\)\W*$"
        prose = [l for l in lines if not re.match(r"(?i)^\W*(?:headline|description|button|cta)\W*:|^#+\s", l) and not re.match(button_line, l)]
        prose = [l for l in prose if not re.match(r"(?i)^(?:hi|hey|hello|dear)\b[^.!?]{0,30},$", l)]
        asked = next((i for i, l in enumerate(lines) if re.match(button_line, l)), None)
        step = step or ("book" if any(re.search(BOOKS, re.sub(r"(?i)free shipping", "", t)) for t in buttons) else None)
        if step == "book":
            for s in sentences(everything):
                if re.search(MONEY, s) and not re.search(SAVING, s):
                    add("price-before-call", "Sell the call or visit and leave money for the conversation. Keep it only if the brief asks, or if something charges or renews by itself.", s)
        if prose:
            first = sentences(visible(prose[0]))[0] if sentences(visible(prose[0])) else ""
            small = set("the a an to of in on for and or your you is it with this that at be are we our get from us by as".split())
            a, b = ({w.lower().strip(".,'’") for w in words(x)} - small for x in (head, first))
            if len(a) >= 3 and len(a & b) / len(a) >= 0.5:
                add("repeats-headline", "Add something new: what's special about it, or why it matters to them.", first)
            if re.match(STORY, first):
                add("story-opening", "Open on the reader and what they get.", first)
        above = [l for l in (lines[:asked] if asked is not None else lines) if l in prose and len(words(l)) > 6]
        last = sentences(visible(above[-1]))[-1] if above and sentences(visible(above[-1])) else ""
        if (re.search(MONEY, last) and not re.search(SAVING, last) and len(prose) > 1) or re.search(r"(?i)\bcancel\b|\bafter that,? it['’]s\b", last):
            add("ends-on-cost", "End on a benefit, a guarantee or an extra. Move terms to the middle.", last)
        for m in re.finditer(CHORE, text):
            add("homework", "Offer to do it for them, or leave it until after they've said yes.", m.group(0))

    # Reading
    limits = {"email": 400, "cold": 125, "ad": 150, "transactional": 200, "message": 200}
    if n > limits.get(kind, 10 ** 6):
        add("too-long", f"{n} words. {kind.capitalize()} copy usually holds up to about {limits[kind]}.")
    sents = sentences(text)
    paras = [p for p in re.split(r"\n\s*\n", text) if words(p)]
    if kind != "subject":
        for p in paras:
            if len(words(p)) > (75 if kind in MAIL or kind == "ad" else 130 if kind == "document" else 100) and p.count("\n") < 2:
                add("dense-paragraph", f"{len(words(p))} words. Split it where the thought turns.", p)
        for s in sents:
            if len(words(s)) > 32:
                add("long-sentence", f"{len(words(s))} words.", s)
    bangs = text.count("!")
    shouted = [w for w in re.findall(r"\b[A-Z]{4,}\b", text) if w not in {"HTML", "FAQS", "ASAP", "HVAC", "NASA"}]
    if bangs > 2 or len(shouted) > 2:
        add("shouting", f"{bangs} exclamation marks, {len(shouted)} words in capitals.")
    if text.count("?") >= 4 and n < 300 and kind != "hook":
        add("question-pile", f"{text.count('?')} questions in {n} words. Answer some of them instead.")
    if n >= 60 and kind not in {"newsletter", "cold", "hook"} | EVERYDAY:
        me = len(re.findall(r"\b(?:we|our|ours|us|I|my)\b", text))
        you = len(re.findall(r"\b(?:you|your|yours)\b", text, re.I))
        if me > you and me >= 5:
            add("me-first", f"we/our/I {me} times, you/your {you} times.")
    lens = [len(words(s)) for s in sents if len(words(s)) > 2]
    if len(lens) >= 8 and statistics.pstdev(lens) / statistics.mean(lens) < 0.32:
        add("even-rhythm", f"{len(lens)} sentences, nearly all around {round(statistics.mean(lens))} words.")
    run = best = 0
    for p in paras:
        run = run + 1 if len(sentences(p)) == 1 and len(words(p)) <= 10 else 0
        best = max(best, run)
    if best >= 6 and kind not in {"ad", "page", "hook", "message"}:
        add("one-line-stack", f"{best} one-line paragraphs in a row.")
    if n >= 80:
        w = [x for x in words(text) if re.search("[a-z]", x)]
        grade = 0.39 * n / max(1, len(sents)) + 11.8 * sum(map(syllables, w)) / max(1, len(w)) - 15.59
        if grade > 9.5:
            add("hard-to-read", f"About grade {grade:.0f}. Shorter words and sentences help on a phone.")

    order = {"error": 0, "warn": 1, "note": 2}
    found.sort(key=lambda f: order[f["level"]])
    return {"type": kind, "words": n, "findings": found, "waived": sorted(waived)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="file(s) to check, or - for standard input")
    ap.add_argument("--type", choices=TYPES, default="email")
    ap.add_argument("--facts", help="COPY.md: turns on 'Never say' and number checks")
    ap.add_argument("--brief", help="the notes it was written from: warns when too much wording is lifted")
    ap.add_argument("--today", help="YYYY-MM-DD, for checking deadlines on the send date")
    ap.add_argument("--next", choices=["book", "buy"], help="what the button does; guessed from its words if left out")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list-rules", action="store_true")
    a = ap.parse_args()
    if a.list_rules:
        for k, (lvl, d) in RULES.items():
            print(f"{lvl:5}  {k:25} {d}")
        return 0
    if not a.files:
        ap.print_usage(sys.stderr)
        return 1
    try:
        facts = Path(a.facts).read_text(encoding="utf-8") if a.facts else None
        brief = Path(a.brief).read_text(encoding="utf-8") if a.brief else None
        today = dt.date.fromisoformat(a.today) if a.today else None
        results = []
        for f in a.files:
            raw = sys.stdin.read() if f == "-" else Path(f).read_text(encoding="utf-8")
            if not raw.strip():
                raise ValueError(f"{f} is empty")
            results.append({"file": f, **check(raw, a.type, facts, today, a.next, brief)})
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"check.py: {e}", file=sys.stderr)
        return 1
    if a.json:
        print(json.dumps(results, indent=1, ensure_ascii=False))
    else:
        for r in results:
            c = {lvl: sum(f["level"] == lvl for f in r["findings"]) for lvl in ("error", "warn", "note")}
            print(f"{r['file']} ({r['type']}, {r['words']} words): {c['error']} errors, {c['warn']} warnings, {c['note']} notes")
            for f in r["findings"]:
                print(f"  {f['level'].upper():5} {f['rule']}: {f['detail']}" + (f"  «{f['quote']}»" if f["quote"] else ""))
            if r["waived"]:
                print("  waived: " + ", ".join(r["waived"]))
    return 2 if any(f["level"] != "note" for r in results for f in r["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
