---
slug: "jobs-board"
title: "One Board for Hundreds of Companies"
summary: "Hundreds of career pages and job boards, and most postings don't fit. So I built one board that checks them every evening and keeps what fits."
pitch: "No one can check 500 career pages every evening. So I stopped trying and built a board that does."
role: "[Placeholder]"
stack: [{"name":"Python","why":"The evening tracker, the filters and the small server behind the board"},{"name":"HTML/CSS/JavaScript","why":"The board itself, on my computer and on my phone over a private network"},{"name":"Claude Code","why":"The careful read of each opening that is left, and CVs on request"},{"name":"Codex","why":"Pulls plain facts out of each posting's text"}]
variant: "tool"
domain: ["ai-tools"]
tech: ["python","javascript","claude"]
status: "live"
year: null
cover: {"src":"/jobs-board/hero.webp","alt":"Illustration: a wall of about a hundred careers pages, a few of them highlighted, passes through four steps (rules, score, review, careful read) into one board on a phone with three blank job cards marked fits, fits and borderline.","fit":"cover"}
hero: {"type":"image","src":"/jobs-board/hero.webp","alt":"Illustration: a wall of about a hundred careers pages, a few of them highlighted, passes through four steps (rules, score, review, careful read) into one board on a phone with three blank job cards marked fits, fits and borderline.","fit":"cover","caption":"Hundreds of pages in, one short list out."}
links: {}
featured: false
order: 9
longform: true
devStatus: inUse
availability: private
---

<p class="hook">Looking for a job in Israeli tech means hundreds of companies, each with its own careers page. Some of them post something new every day, and most of what appears isn't for me.</p>

No one opens 500 careers pages every evening. The job boards that are supposed to help often repost the same openings, sometimes under a recruiting agency's name, so the same job shows up three times and the right one still gets missed.

## What was actually wrong

It wasn't one problem but three, and each made the others worse. The openings were scattered across too many places. Most of them didn't fit, so finding the right ones meant reading the wrong ones. And there were simply too many companies to follow by hand, so a good opening could be found late, or not at all.

I wanted one place that is pleasant to open every evening, that shows only openings that fit, and that watches all the companies so I don't have to.

## One place

The board runs on my computer and opens on my phone over a private network. Each opening gets a card: the company, the role, the years of experience asked for, how many days it has been open, and when the tracker first saw it. If an opening disappears from the company's site, the card says so.

A click opens the job page: the requirements pulled out of the posting, a short Hebrew summary for skimming, the company's details and links to the original. Three buttons: make a CV for this job, I applied, not relevant. "I applied" moves it to a tracking tab, where I log replies and interviews as they come.

One rule I set early: the board only records. It never applies, never fills in a form and never sends personal details anywhere. Applying is always mine.

Pleasant also means fast. At one point the list sat on "Loading…" for up to 48 seconds. The duplicate check was comparing every pair of openings, about 150 thousand pairs, again after every change. Now a quick bound skips pairs that can't match, with exactly the same result, and the list comes back in about 0.3 seconds.

## Only what fits

Most of the work is deciding what not to show. I ordered it by cost: cheap checks first, and the careful read only for what is left.

1. Plain rules drop the obvious mismatches: too many years, the wrong location, student roles, the wrong kind of job.
2. Facts pulled from each posting's text get a score from 0 to 100. Below the line, it's out.
3. A fast review of the remaining facts sorts them into no, maybe and yes.
4. A careful read of each opening that's left, up to 40 a day. Only "fits" and "borderline" reach the main list.

<figure class="shot" style="margin:32px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 440" role="img" aria-labelledby="jbt jbd" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;font-family:inherit"><title id="jbt">How hundreds of companies become one short list</title><desc id="jbd">Every evening the tracker checks 502 companies and six job boards. Plain rules drop the obvious mismatches. Facts pulled from each posting are scored from 0 to 100, and low scores are dropped. A fast review sorts the rest into no, maybe and yes. A careful read, up to 40 a day, decides fits or borderline. Only those reach the board. Everything dropped is kept in a collapsed section at the bottom.</desc><defs><marker id="jba" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="jbm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="10" y="10" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145" y="32" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">502 companies + 6 job boards</text><text x="145" y="50" text-anchor="middle" font-size="12.5" fill="#9aa3ae">checked every evening</text><path d="M145 62 L145 84" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#jba)"/><rect x="10" y="86" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145" y="108" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Rules</text><text x="145" y="126" text-anchor="middle" font-size="12.5" fill="#9aa3ae">years, location, kind of role</text><path d="M145 138 L145 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#jba)"/><rect x="10" y="162" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145" y="184" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Score 0–100</text><text x="145" y="202" text-anchor="middle" font-size="12.5" fill="#9aa3ae">facts from the posting text</text><path d="M145 214 L145 236" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#jba)"/><rect x="10" y="238" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145" y="260" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Fast review</text><text x="145" y="278" text-anchor="middle" font-size="12.5" fill="#9aa3ae">no · maybe · yes</text><path d="M145 290 L145 312" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#jba)"/><rect x="10" y="314" width="270" height="52" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="145" y="336" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Careful read</text><text x="145" y="354" text-anchor="middle" font-size="12.5" fill="#9fd9c6">up to 40 a day</text><path d="M145 366 L145 388" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#jba)"/><rect x="310" y="86" width="120" height="280" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="370" y="212.0" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">Not a fit</text><text x="370" y="230.0" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">kept, collapsed</text><text x="370" y="248.0" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">at the bottom</text><path d="M280 112 L308 112" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#jbm)"/><path d="M280 188 L308 188" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#jbm)"/><path d="M280 264 L308 264" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#jbm)"/><path d="M280 340 L308 340" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#jbm)"/><rect x="10" y="390" width="270" height="40" rx="20" fill="#171b1f" stroke="#5cc8a8" stroke-width="1.5"/><text x="145" y="415" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">The board: fits, then borderline</text></svg><figcaption>Cheap checks first. The careful read is saved for the few openings that are left.</figcaption></figure>

Each step had to earn its place. I set the score line against 108 openings that already had a careful assessment. The lowest borderline one scored 40, so the line is at 30, with ten points of margin. The fast review was tested on 25 openings already judged fits or borderline, without seeing those answers. It dropped none of the fits and one of twelve borderline. When I spot-checked ten of its rejections against the posting text, nine were right. The wrong one came from a table cell that cut "or related" off a degree requirement. That became a rule, and three more openings went back into the queue.

Nothing is deleted. Openings judged "no" sit in a collapsed section at the bottom, still there if I look. "Not relevant" needs a reason, from a short list or in my own words, and those reasons become lessons that tune the filters. The same opening posted on two boards becomes one card. And roles too senior for today, but of the kind I want in about two years, get their own tab instead of disappearing.

## Hundreds of companies, every evening

Every evening the tracker checks 502 companies at the source, on their own careers pages, and six job boards on top of them. On one recent evening that came to 209 new openings. After the rules, 28 were left for a careful read.

It also notices when an opening closes. A posting counts as closed only after two signs at least 20 hours apart. A page that fails to load, or blocks automated checks, doesn't count as a sign.

## How it's used now

I open one page. Everything on it has already been checked against every company I follow and cut down to what fits. There's no message for every opening, just one summary at the end of the day. I read, decide, and apply myself.
