---
slug: "agent-system"
title: "My Agent System"
summary: "A private system of AI agents that runs my projects through one Telegram chat, and the architecture that keeps it cheap enough to run every day."
pitch: "I have a lot of ideas, so I built agents to carry them out. Then I measured what running them cost."
role: "I shaped the structure: an ideas manager that turns ideas into agents, one core agent that delegates, tickets and a control center. I identified the cost problem, wrote the spec for the memory architecture and set the targets and approval terms. I required a real test of the session cycle, and decided to keep the simple version after the experiment. Agents ran the measurements, the build and the experiments."
stack: [{"name":"Claude Code","why":"The core agent, permanent agents and fresh sub-agents"},{"name":"Codex","why":"A second workforce on a separate quota, in a sandboxed folder"},{"name":"Telegram","why":"The only channel between me and the system"},{"name":"Python (standard library)","why":"Scheduler, tickets and context meter, with no model in the loop"},{"name":"Raspberry Pi","why":"Home infrastructure and an always-on paper trading run"},{"name":"faster-whisper","why":"Free offline transcription of my voice messages"}]
variant: "tool"
domain: ["ai-tools"]
tech: ["python","claude"]
status: "live"
year: null
cover: {"src":"/agent-system/hero.webp","alt":"Diagram: the user talks over Telegram to one core agent, which fans out to ten permanent agents, each with temporary workers below.","fit":"cover"}
hero: {"type":"image","src":"/agent-system/hero.webp","alt":"Diagram: the user talks over Telegram to one core agent, which fans out to ten permanent agents, each with temporary workers below.","fit":"cover","caption":"One voice, many hands: the core agent is the only one that talks to me."}
links: {}
metrics: [{"value":"275K → 74K","label":"average context per model call"},{"value":"742K → 204K","label":"peak context"},{"value":"−65%","label":"input tokens per output token"}]
featured: false
order: 2
longform: true
devStatus: inUse
availability: private
tier: "core"
card: {"eyebrow": "Systems architecture", "meta": "In daily use · private system", "short": "More ideas than hands. I built a system of AI agents that works through one Telegram chat, then cut its running cost by measuring it.", "problem": "I have more ideas than time to build them, and AI agents that run every day have to stay cheap enough to keep running.", "built": "One core agent that talks to me in Telegram and delegates to permanent agents and short-lived workers, with tickets, a scheduler written as plain code, and a memory architecture I specified.", "value": "Average context per model call went from 275K to 74K tokens, and input tokens per output token fell by 65%."}
---

<p class="hook">On a bad day, every message I sent my agent made it reread half a million tokens.</p>

It started with ideas. I have a lot of them, some that stay ideas for years and some I want built quickly, so the first agent I set up was an ideas manager: each idea gets a folder and a conversation where the agent records, summarizes and pushes back. When an idea matures, it becomes an agent of its own. Seven of today's ten permanent agents started that way.

It isn't a chat: each agent gets a task, rules and a quality bar, works on its own and returns a result for review.

## What it does today

- A career agent scans new job postings every day and tailors CV drafts from a detailed record of my work. A separate reviewer scores each draft and flags any claim that record doesn't back. I always submit myself.
- Projects built through it include the [book agent](/projects/book-agent/), the [English coach](/projects/english-speaking-coach/), the [home TV and phone remote](/projects/home-tv-remote/) and the [wedding invite kit](/projects/wedding-invite-kit/).

## One voice, many hands

There is one **core agent**, and it is the only one that talks to me: it hands each task to the right worker, checks the result and reports back.

At first it did a lot of the work itself. So I asked it: every side task, do you do it yourself? That bloats your context. Wouldn't it be better to open a sub-agent for each request, and just manage? Since then, every side task goes to a worker.

Below it are **permanent agents**, each owning one area, whose identity, task and memory live in files, and below them **temporary workers**: a fresh Claude sub-agent, or a Codex worker in a sandboxed folder.

<div class="beat stacked">
<p>Every hand-off follows the same contract: the task and only the context it needs go down, and a report of one page at most comes up.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 560" role="img" aria-labelledby="flowet flowed" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit"><title id="flowet">How a request or a scheduled event flows through the system</title><desc id="flowed">A Telegram message or a scheduler check reaches the core agent. The scheduler is code and stays silent unless its check exits with 1. The core agent reads its short state, opens a ticket and hands the task, with only the context it needs, to a permanent agent, a Claude sub-agent or a Codex worker. A one-page report comes back, the core agent verifies it and sends one reply.</desc><defs><marker id="ahe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="ahem" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="10" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Telegram message</text><text x="105" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">from me</text><rect x="240" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Scheduler check</text><text x="335" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">code, once a minute</text><rect x="290" y="92" width="140" height="44" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="360" y="111" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">exit 0</text><text x="360" y="127" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">silent · 0 tokens</text><path d="M335 68 L360 90" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#ahem)"/><path d="M105 68 L105 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><path d="M270 68 L270 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="277.38" y="142.5" width="149.24" height="20.5" rx="6" fill="#0f1214"/><text x="352" y="156" text-anchor="middle" font-size="11.5" fill="#5cc8a8">exit 1 wakes the core</text><rect x="40" y="162" width="360" height="74" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="186" text-anchor="middle" font-size="17" font-weight="600" fill="#e8eaed">Core agent</text><text x="220" y="204" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">reads its short state</text><text x="220" y="222" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">opens a ticket · picks who does it</text><path d="M220 236 L77 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="10" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="77" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Permanent agent</text><text x="77" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">own identity</text><text x="77" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">and memory</text><path d="M220 236 L220 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="153" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Claude sub-agent</text><text x="220" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">fresh instance</text><text x="220" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">Sonnet for triage</text><path d="M220 236 L363 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="296" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="363" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Codex worker</text><text x="363" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">separate quota</text><text x="363" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">sandboxed folder</text><rect x="100.99999999999999" y="251.5" width="238.00000000000003" height="21.5" rx="6" fill="#0f1214"/><text x="220" y="266" text-anchor="middle" font-size="12.5" fill="#5cc8a8">task + only the context it needs</text><path d="M77 366 L150 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahem)"/><path d="M220 366 L220 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahem)"/><path d="M363 366 L290 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahem)"/><rect x="132.35999999999999" y="382" width="175.28000000000003" height="21" rx="6" fill="#0f1214"/><text x="220" y="396" text-anchor="middle" font-size="12" fill="#9aa3ae">report, one page at most</text><rect x="40" y="420" width="360" height="58" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="445" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Core agent verifies</text><text x="220" y="463" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">tests pass · diff sane · deploy logged</text><path d="M220 478 L220 502" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="110" y="504" width="220" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="529" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">One reply in Telegram</text></svg><figcaption>A message or a scheduled check reaches the core agent, goes down with minimal context, and comes back as a short report the core agent verifies.</figcaption></figure>
</div>

Delegating also made the work parallel: at one point about twenty tasks ran at once. So I had the core agent build itself a ticket system: every hand-off gets a ticket, kept out of its context until needed, and code checks every morning for anything stuck. Within a week, more than 100 tickets were opened. When tasks still dropped without my noticing, I asked for a control center: a phone screen, with no model behind it, showing what is running, what failed and what waits for me, where I can also answer. The first thing it showed was a scheduled job firing every minute and a half.

## The problem: one conversation that never ended

Everything runs through the core agent. Then my weekly token budget ran out, and the system went silent until it reset.

I used the pause to write it a spec for a new memory. The principle: don't compress the context when it fills up, prevent it from piling up. Each stage ends with a distilled conclusion, the reasoning kept separately, and the next starts in a clean session. On top of that I designed a full layered memory manager, whose maintenance cost grows at most linearly, and expected that sophisticated part to fix the problem.

The spec's first stage was to measure, from the transcripts on disk. Before the fix, the core agent averaged **275,000 tokens of context per model call**, with a peak of 742,000. On the worst day it read about 113 million input tokens to write about 110 thousand.

Almost all of that was rereading: the launcher resumed the same conversation every time, so every message, alert and tool call reloaded the whole history.

> The most expensive decision in the system was one launch flag.

When I approved the implementation, I set a target of 30–60K tokens of context, with 150K as an exception, not a goal. Keep building the full architecture even if the first change saves 90%. And show me before and after, in numbers.

## The fix: small state, short sessions

The fix is the principle from the spec, applied to the real cause, in three memory layers. **L1** is the current state, up to about 4.5 KB, loaded into every new session. **L2** is the log and the decisions, opened only when needed. **L3** is the archive, including our full conversation.

At every task boundary, the core agent updates L1 and the log, then **ends its own session on purpose**. The launcher opens a fresh one, which starts from L1 alone. A context meter nudges at 60,000 tokens and insists at 150,000.

The live test of that cycle failed, and then failed again: the terminal hung and no reply came in Telegram, though the simulated crash tests had passed. So I redefined success: the new session starts, loads its memory, starts the scheduler and answers me in Telegram. And I required that a fault in the memory mechanism put the agent into a limited working mode instead of taking it down.

## The fancy version lost

Before the full memory manager went in, it was tested in isolation against a simpler version, on the same tasks. The layered version cut the opening context by about 77% and passed every check. It also used **92% more input tokens in total**, because pulling in the deeper layers cost more than it saved. It was a small test, two scenarios with one run per version, so it proves little.

This was the version I had expected to win, and it lost. I decided to keep the simple version running, and to leave the full manager as an experiment for later. The principle I wrote before measuring held, my expectation didn't, and only measuring told the two apart.

## What changed, in numbers

Same measurement, same main conversation, before and after the change:

- **Average context per call:** 275K → 74K.
- **Peak context:** 742K → 204K.
- **Input tokens per output token:** 496 → 175.

The average is still above the 30–60K target, but about 98% of the meter readings stayed under the 150K ceiling. Codex work, on its own quota, is not included.

## Silence should be free

The scheduler is code that checks once a minute: **exit 0 means nothing happened and costs zero tokens; exit 1 wakes the core agent.** 22 of the 57 active triggers are pure code.

## Still planned

The full memory manager, to be retested with a larger history, and an automatic hand-over of the core agent, which stays manual until message delivery in Telegram is proven reliable. Until then, every new session starts from a file of about 4.5 KB, not from half a million tokens of history.
