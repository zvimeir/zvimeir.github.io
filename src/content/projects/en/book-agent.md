---
slug: "book-agent"
title: "The Book Agent"
summary: "A personal library agent: a list built in conversation, a model-free price scan of Hebrew bookstores every morning, and a rule about when it may believe a fact."
pitch: "My agent was confidently wrong about my own bookshelf. So I taught it what counts as evidence."
role: "[Placeholder]"
stack: [{"name":"Python","why":"Store scanners, matching, translation check, evidence log and the page server"},{"name":"Claude Code","why":"The agent itself: builds the list in conversation and digests feedback"},{"name":"Codex","why":"Much of the build and the data-fix rounds, against written standards"},{"name":"Telegram","why":"Where I tell the agent what I read, own and want"},{"name":"HTML/CSS/JavaScript","why":"The books page, an installable web app for my phone"}]
variant: "tool"
domain: ["ai-tools"]
tech: ["python","claude","javascript"]
status: "live"
year: null
cover: {"src":"/book-agent/library-hero.webp","alt":"A long row of shelves full of books in a library reading room, with readers at wooden tables beside them","fit":"cover"}
hero: {"type":"image","src":"/book-agent/library-hero.webp","alt":"A long row of shelves full of books in a library reading room, with readers at wooden tables beside them","fit":"cover","caption":"Photo: Davide Cantelli, New York Public Library (CC0, via Wikimedia Commons)"}
links: {}
featured: false
order: 7
longform: true
devStatus: live
availability: private
card: {"short": "Series, partial translations and four stores were too much to track. An agent keeps my library and scans Hebrew bookstores every morning, without a model."}
---

<p class="hook">I knew which books I wanted. I didn't know which of them existed in Hebrew, which I already had, or which one was sitting in a store for 21 shekels.</p>

The book agent is one of the agents in my private agent system. It keeps my personal library: what I own, what I want and what I've read. Every morning it checks Hebrew bookstores for the books I want.

<figure class="shot"><img src="/book-agent/diagram.webp" alt="Flow diagram: I tell the agent in Telegram, it keeps one list of 209 books, a model-free morning scan checks four stores, the books page shows the result, and feedback flows back as exclusions and lessons." width="1600" height="900" loading="lazy" /><figcaption>One list, checked every morning, corrected by the person who reads the books.</figcaption></figure>

It is a tool for one reader, not a product. Building it turned out to be mostly about one question: when is an agent allowed to believe something?

## The problem: series, translations and four stores

I read mostly fantasy and science fiction, and I read in series. My shelves have gaps in them.

Hebrew translation makes the gaps hard to track. A publisher translates the first three books of a series and stops. One English book comes out in Hebrew as two volumes. A used copy appears in a store and is gone a week later.

Which book belongs to which series, whether it was translated, and who has it cheap right now: that doesn't fit in my head. Checking it by hand is exactly the kind of chore I never get to.

## Building the list by talking

I didn't fill in a spreadsheet. I told the agent in Telegram, one series at a time: "I've read all of Narnia, and I want the whole series at home." Sometimes I just sent a photo of a shelf. The agent merged the entries, removed duplicates and asked about the books that were missing.

<div class="beat">
<p>Today the list has 209 books: 57 I own, 118 I want and 34 I'm still considering. On my phone it's a wall of series, each with a bar showing how much of it I have.</p>
<figure class="phone"><img src="/book-agent/library.webp" alt="The books page on a phone, in Hebrew: My Library, with counts of 209 books, 57 owned, 118 wanted and 34 maybe, a search box, filters, and series covers with progress bars" width="260" height="507" loading="lazy" /><figcaption>The series view. The page is in Hebrew.</figcaption></figure>
</div>

The list is one file, and it is the only source of truth for what I own and what I want. No script is allowed to add a book to it on its own.

<div class="beat">
<p>Some series belong to bigger worlds. Brandon Sanderson's Cosmere has seven parts. Books I don't have yet show up as "missing from the list", and they stay outside it until I add them. The agent can suggest. Only I decide what I want.</p>
<figure class="phone"><img src="/book-agent/universe.webp" alt="The Cosmere world card: 8 of 24 owned, 3 read, 7 parts, followed by The Stormlight Archive with The Way of Kings in two Hebrew volumes, one marked owned and one marked wanted" width="260" height="507" loading="lazy" /><figcaption>A world card. The Way of Kings came out in Hebrew as two volumes.</figcaption></figure>
</div>

## Every morning, without a model

Checking prices is a job for a script, not for a language model. Every morning at 09:30 the scheduler runs a Python script over the books I want that exist in Hebrew, up to 40 per run, rotating through the list. It spends no tokens.

It checks four stores. ReBooks sells used books, so any copy in stock counts. At Steimatzky, Indiebook and Opus, it looks for prices under ₪40.

It reads public pages only. It checks robots.txt, waits at least four seconds between requests to the same store, never logs in and never buys.

<div class="beat">
<p>The deals tab shows what it found in the last week, with the price, the store and a link to the product. The purchase is always mine.</p>
<figure class="phone"><img src="/book-agent/deals.webp" alt="The deals tab: deals in stock for books I want, with Ender's Game, Children of the Mind and Brisingr at 21.25 shekels each at ReBooks, a product link and a Feedback to the agent button on each" width="260" height="507" loading="lazy" /><figcaption>Deals found by the morning scan</figcaption></figure>
</div>

One decision went against the data. Simania, the largest Hebrew book database, is rich, and robots.txt allows its book pages. But its terms of use forbid bots and automated scripts without prior written permission. So the agent doesn't touch it. robots.txt is not the only rule that counts.

## The hard part: what counts as a match

The first runs found deals that weren't deals. A short title like *Esh* ("Fire") matched inside longer titles that contained the same word. An English edition of a translated book looked like a cheap Hebrew one. An e-book price looked like the price of a printed copy.

So a match is now a whole title. Before it, the only thing allowed is the series name, or the series and the correct volume number. After it, only words like "part" or "edition". Latin titles, "in English", and digital or audio editions don't count.

<div class="beat">
<p>Rules don't catch everything. So every deal and every book on the page has a button for feedback to the agent. "Not the right book" or "English edition" turns that store link into a permanent exclusion. "Wrong cover" deletes the cover and bans its source.</p>
<figure class="phone"><img src="/book-agent/feedback.webp" alt="The Feedback to the agent sheet for Ender's Game: reasons such as not the right book, English edition, wrong cover and wrong price, a choice of which offer, an optional note and a Send button" width="260" height="507" loading="lazy" /><figcaption>Feedback goes from the page straight to the agent</figcaption></figure>
</div>

The agent then turns each piece of feedback into a lesson, written as a principle plus what changed in the method. "Not the right book" is not a one-time fix. It is permanent knowledge about that link.

## When is the agent allowed to believe something?

Translations are where the agent was most often wrong, and confident about it.

The worst case started at my own shelf. The agent identified a book from a photo as the wrong title. From that one mistake it built a run of "gaps" in the wrong series. When I later wrote "this was already translated", I meant the real series, but the note was read as being about the record it was attached to.

So I wrote an evidence standard. No fact without a page that was actually fetched, or my own direct word. A URL, the words inside a URL, a search result, an earlier report or an agent's memory are not evidence.

Every claim is logged with the book it belongs to and a hash of the fetched page. Before a data fix, the list is backed up. After it, a validation script compares the new list to the backup and fails if any change has no evidence behind it.

The order of sources is fixed too. Hebrew Wikipedia first, then open stores and publishers. A book counts as split into two volumes only with two separate product pages for the exact same title, or my word that I read it that way.

<div class="beat">
<p>The translations tab keeps "not translated" and "unknown" apart. They are different states. The page used to show them the same way, and that hid exactly the books worth checking.</p>
<figure class="phone"><img src="/book-agent/translations.webp" alt="The translations tab: last checked 27.12.2026, next check 10.1.2027, with counts of 118 translated, 27 not translated, 7 unknown and 25 for manual review, and series not yet in Hebrew listed below" width="260" height="507" loading="lazy" /><figcaption>Translation status, checked every two weeks</figcaption></figure>
</div>

## A narrow front door

The page lives on my own computer, and my phone reaches it over my private network with a token. From the page I can change only two things on a book, its status and whether I've read it, plus add a book and send feedback. Every edit is backed up first, written in one atomic step and logged.

The agent works the same way. It updates the list in conversation, under a lock, with a backup.

## What building it taught me

**Scripts for routine, the agent for judgment.** The daily scan has no model in it. The agent comes in for the conversation, the feedback and the fixes, where judgment is actually needed.

**"I don't know" is a valid answer.** Unknown and not translated are separate states, and a fact without evidence stays unknown.

**A correction is knowledge.** If my feedback only fixes today's result, the same mistake comes back tomorrow. Exclusions and lessons make it stick.

**Check the root before you build on it.** One wrong identification turned into a whole series of wrong gaps. Now a book identified from a photo is verified against a product page before it is used to complete a series.

**robots.txt is the minimum.** The terms of use matter too, even when the data is right there.

The agent is live. Recommendations and help at book fairs are planned, not built.
