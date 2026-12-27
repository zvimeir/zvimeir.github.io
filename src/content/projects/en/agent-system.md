---
slug: "agent-system"
title: "My Agent System"
summary: "A private system of AI agents that runs my projects through one Telegram chat, and the architecture that keeps it cheap enough to run every day."
pitch: "Every message made my agent reread its whole history. Then I measured what that cost."
role: "[Placeholder]"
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
order: 6
longform: true
---

<p class="hook">On a bad day, every message I sent my agent made it reread half a million tokens.</p>

I run my projects through a private system of AI agents. A career agent, a finance research agent that paper-trades, an agent for my home Raspberry Pi, one for this site, one for ideas, and a few more. I talk to exactly one of them, in Telegram. This page is not about the code. It is about the architecture, and the decisions that made it cheap and calm enough to run every day.

## The problem: one conversation that never ended

The system worked. Then my weekly token budget ran out in the middle of the week.

I assumed the cause was something clever, like memory that needed compressing. So I measured, from the transcripts Claude Code already keeps on disk, without any model. In the 21 days before the fix, the core agent's conversation averaged **275,000 tokens of context per model call**, with a peak of 742,000. On the worst day it read about 113 million input tokens to write about 110 thousand.

Almost all of that was rereading. The launcher resumed the same conversation every time, so each Telegram message, each scheduler alert and each tool call reloaded the whole history. A single state file, about 26 KB, served as both the current state and the diary.

> The most expensive decision in the system was one launch flag.

## One voice, many hands

Before the fix, it helps to see the shape. There is one **core agent**. It is the only one that talks to me, and its job is to understand what I want, hand it to the right worker, check the result and report back.

Below it are **permanent agents**, each with its own identity, task file and memory. A permanent agent is an identity, not a model instance. The instance can be replaced at any time, because everything it needs is in files.

Below them are **temporary workers**: a fresh Claude sub-agent, or a Codex worker. Codex runs on a separate subscription, in a sandbox that can write only inside its task folder, and never receives personal data.

<div class="beat stacked">
<p>Every hand-off follows the same contract: the task and only the context it needs go down, and a report of one page at most comes up.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 560" role="img" aria-labelledby="flowet flowed" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit"><title id="flowet">How a request or a scheduled event flows through the system</title><desc id="flowed">A Telegram message or a scheduler check reaches the core agent. The scheduler is code and stays silent unless its check exits with 1. The core agent reads its short state, opens a ticket and hands the task, with only the context it needs, to a permanent agent, a Claude sub-agent or a Codex worker. A one-page report comes back, the core agent verifies it and sends one reply.</desc><defs><marker id="ahe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="ahem" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="10" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Telegram message</text><text x="105" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">from me</text><rect x="240" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Scheduler check</text><text x="335" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">code, once a minute</text><rect x="290" y="92" width="140" height="44" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="360" y="111" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">exit 0</text><text x="360" y="127" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">silent · 0 tokens</text><path d="M335 68 L360 90" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#ahem)"/><path d="M105 68 L105 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><path d="M270 68 L270 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="277.38" y="142.5" width="149.24" height="20.5" rx="6" fill="#0f1214"/><text x="352" y="156" text-anchor="middle" font-size="11.5" fill="#5cc8a8">exit 1 wakes the core</text><rect x="40" y="162" width="360" height="74" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="186" text-anchor="middle" font-size="17" font-weight="600" fill="#e8eaed">Core agent</text><text x="220" y="204" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">reads its short state</text><text x="220" y="222" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">opens a ticket · picks who does it</text><path d="M220 236 L77 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="10" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="77" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Permanent agent</text><text x="77" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">own identity</text><text x="77" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">and memory</text><path d="M220 236 L220 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="153" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Claude sub-agent</text><text x="220" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">fresh instance</text><text x="220" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">Sonnet for triage</text><path d="M220 236 L363 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="296" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="363" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Codex worker</text><text x="363" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">separate quota</text><text x="363" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">sandboxed folder</text><rect x="100.99999999999999" y="251.5" width="238.00000000000003" height="21.5" rx="6" fill="#0f1214"/><text x="220" y="266" text-anchor="middle" font-size="12.5" fill="#5cc8a8">task + only the context it needs</text><path d="M77 366 L150 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahem)"/><path d="M220 366 L220 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahem)"/><path d="M363 366 L290 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahem)"/><rect x="132.35999999999999" y="382" width="175.28000000000003" height="21" rx="6" fill="#0f1214"/><text x="220" y="396" text-anchor="middle" font-size="12" fill="#9aa3ae">report, one page at most</text><rect x="40" y="420" width="360" height="58" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="445" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Core agent verifies</text><text x="220" y="463" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">tests pass · diff sane · deploy logged</text><path d="M220 478 L220 502" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><rect x="110" y="504" width="220" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="529" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">One reply in Telegram</text></svg><figcaption>A message or a scheduled check reaches the core agent, goes down with minimal context, and comes back as a short report the core agent verifies.</figcaption></figure>
</div>

New agents don't just appear. The core agent writes a short spec, I approve it, and the agent runs a trial task before the registry marks it active. Today there are ten permanent agents: three active and seven still in trial.

The core agent also doesn't take a worker's word for it. Before it tells me something is fixed, the tests have to pass, the diff has to make sense and the deployment has to be logged.

## Memory in layers, and a session that ends on purpose

The fix had two parts: keep the state small, and stop the conversation from living forever.

**Three layers.** L1 is the current state: what's in progress, what's waiting on me, deadlines and standing rules. It is capped at about 4.5 KB and loaded into every new session. Each standing rule is marked as something I said explicitly or something the agent inferred, because an inference is not a permission. L2 is the log, the index and the decisions, opened only when a task needs them. L3 is the archive and the full conversation with me, kept word for word and reached by direct pointer.

<div class="beat stacked">
<p><strong>A session cycle.</strong> At every task boundary the core agent updates L1 and the log, then ends its own session. The launcher opens a fresh one, and a start-up hook injects L1.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 500" role="img" aria-labelledby="memet memed" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit"><title id="memet">Memory layers and the session cycle</title><desc id="memed">Three memory layers: L1 is the current state, at most 4.5 KB, loaded into every new session. L2 is the log, index and decisions, opened only when needed. L3 is the archive and the full conversation, kept word for word and reached by direct pointer. Below, the session cycle: work on a task, at the task boundary update L1 and the log, end the session on purpose, and a fresh session starts by loading L1. A context meter nudges at 60K tokens and insists at 150K.</desc><defs><marker id="ahe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="ahem" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="70" y="10" width="300" height="52" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="32" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">L1 · current state</text><text x="220" y="50" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">≤ 4.5 KB · loaded into every new session</text><rect x="40" y="70" width="360" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="92" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">L2 · log, index, decisions</text><text x="220" y="110" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">opened only when a task needs them</text><rect x="10" y="130" width="420" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="152" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">L3 · archive and full conversation</text><text x="220" y="170" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">kept word for word · reached by direct pointer</text><text x="220" y="230" text-anchor="middle" font-size="12" fill="#5cc8a8" letter-spacing="1">THE SESSION CYCLE</text><rect x="20" y="250" width="170" height="60" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="285" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Work on one task</text><rect x="250" y="250" width="170" height="60" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="276" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Task boundary</text><text x="335" y="294" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">update L1 and the log</text><rect x="250" y="370" width="170" height="60" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="396" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">End the session</text><text x="335" y="414" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">on purpose</text><rect x="20" y="370" width="170" height="60" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="105" y="396" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Fresh session</text><text x="105" y="414" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">loads only L1</text><path d="M190 280 L248 280" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><path d="M335 310 L335 368" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><path d="M250 400 L192 400" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><path d="M105 370 L105 312" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahe)"/><text x="220" y="472" text-anchor="middle" font-size="12.5" fill="#9aa3ae">Context meter: a nudge at 60K tokens, insistence at 150K</text></svg><figcaption>Three memory layers, and the cycle that keeps the core agent's context short.</figcaption></figure>
</div>

A context meter reads the transcript before each prompt. It nudges at 60,000 tokens and insists at 150,000. The target is 30–60K.

Some things are never compressed. The full conversation with me is archived as is, with monthly checksums. The ideas agent keeps every idea, even half-formed or rejected ones, because a rare detail may turn out to be a binding condition.

## The fancy version lost

The plan on paper was a full memory manager: layered retrieval, versioned state, maintenance queues. Before building it into the core, I tested it in isolation against a simpler arm without the layered retrieval, on the same tasks.

The layered version cut the opening context by about 77% and stayed correct. It also used **92% more input tokens in total**, because pulling in deeper layers cost more than it saved. It was a small test, two scenarios, so it proves little. But it was enough to keep the simple version running and leave the full manager as a planned experiment, to repeat with a larger history.

## What changed, in numbers

Same measurement, same main conversation, the week after the change (21–27 December) against the 21 days before it:

- **Average context per call:** 275K → 74K.
- **Peak context:** 742K → 204K.
- **Input tokens per output token:** 496 → 175.
- **Per active day:** about twice the output, with 25% less input.
- **Sessions:** one endless conversation → many short ones, 8 to 18 a day that week.

The average is still above the 30–60K target. About 98% of the meter readings were under the 150K ceiling. Codex work runs on its own quota and is not in these numbers.

## A scheduler that costs nothing while it waits

Scheduled work used to wake the core agent with long prompts. Now the scheduler is plain code that checks once a minute, and many triggers are commands rather than prompts.

The contract is simple. **Exit 0 means nothing happened, and costs zero tokens. Exit 1 wakes the core agent with the command's output.** Anything else is an error. A trigger is marked as fired before it runs, so a failing command can't loop.

The scheduler itself runs as a background loop that stays silent until there is an event, then exits and wakes the core agent once. Of the 56 active triggers, 22 are pure code. The nightly stock data run, for example, is a script; a model is needed only when it fails.

## Tickets, because something fell through

During the memory change, a task to evaluate a free market-data source was written down with the condition "after the upgrade". It never made it into L1, the log or the scheduler. It was simply forgotten, until I asked about it.

So now every task the core agent hands off gets a ticket: an owner, a status, a next step and references. Tickets are not loaded into context. A daily code check flags tickets that went stale, tickets that are due, deferred tasks whose start condition may have arrived, and plan files that have no ticket. Since then there have been 85 tickets, 64 of them done.

## Permissions: who may do what

The core agent may read, propose and update its own task state. It needs my approval to create a permanent agent or widen its powers, to act on my behalf outside the system (send, publish, buy, delete), to expose sensitive information to another agent, to run expensive jobs beyond an agreed budget, or to change the rules themselves.

Tools are either **private**, visible only to the core agent (the Telegram channel, the scheduler, the Codex launcher, tickets, local transcription), or **shared**, listed for the agents in a short catalog, like a general training lab for small neural networks. Being in the catalog doesn't grant use. Each request is weighed by purpose, permission, cost and risk.

Some approvals are standing, but narrow. Changes to the home Pi, for example, are approved per Telegram message, always with a backup and a way back, and never while someone is watching TV.

## Self-healing, not alerts

Early on, systems sent me messages: a daily line here, a warning there. It was noise. The rule now: a system handles failures with a deterministic mechanism, shows its status only in its own app, and escalates to a file that an agent picks up. I'm contacted only when the agent can't resolve it.

The launcher is an example. If the core session crashes, it restarts it after a growing delay, and stops after five crashes in thirty minutes. The start-up hook never blocks: if it fails, the session starts in a limited mode and logs why.

## Cheap where it can be

- **No model for deterministic work.** If a script can do it, a script does it.
- **The cheapest model that fits.** Routine triggers, like the daily job triage, go to a Sonnet sub-agent rather than the core agent.
- **A funnel before judgement.** Code filters first, a quick triage decides yes, maybe or no, and only a few items get a full evaluation, with a daily cap of 40.
- **Fresh and small.** Site work runs as one fresh sub-agent per unit, with only that unit, the relevant rules and recent fixes of the same kind.
- **Fixed-length reports.** Every worker returns one page at most, with links to the details.
- **More Codex.** When I checked one week, Claude was at 60% of its weekly limit and Codex at 3%. Building and analysis now default to Codex, with the core agent coordinating.
- **Local and free.** Voice messages are transcribed offline with a Hebrew speech model on my own GPU.

## What I learned

**Measure before you optimise.** An earlier report wrote that Claude's usage wasn't visible. It was, in the transcripts. The real cost was one launch flag, not the memory design.

**Give the simple version a fair fight.** Complexity has to beat it on the same tasks. Here it didn't, yet.

**Silence should be free.** If nothing happened, nothing should run on a model.

**If it isn't written somewhere indexed, it doesn't exist.** A note in a side file is not a task.

**Lessons are principles, not rule lists.** After one round of corrections, a long checklist of past mistakes made the next result no better. What helped was a principle tied to context, plus a change in method that catches the problem earlier.

**The human keeps the irreversible decisions.** Agents propose, build and verify. I approve what can't be undone.

## Limits, and what is still planned

- The full layered memory manager, to be retested with a larger history.
- An automatic hand-over of the core agent itself. It stays manual until message delivery is proven reliable on both channels, because Telegram is my only interface.
- A known limit: the scheduler runs only while the core session is open.
