---
slug: "competitive-intelligence-skill"
title: "Competitive Intelligence Skill"
summary: "A skill for AI agents that grounds competitor research in evidence and makes comparisons easier to check."
pitch: "A competitor table where every cell can be traced back to its evidence."
role: "[Placeholder]"
stack: [{"name":"Agent skill (SKILL.md)","why":"One folder for Claude Code, Codex or another agent"},{"name":"Markdown records","why":"The evidence behind every company and product"},{"name":"Python","why":"Project setup and sync into the comparison tables"},{"name":"XLSX / CSV","why":"Filterable competitor database, rebuilt from the records"}]
variant: "tool"
domain: ["ai-tools","research"]
tech: ["python"]
status: "open-source"
year: null
cover: {"src":"/competitive-intelligence-skill/hero.webp","alt":"A line links the 90-day audit log retention for P01 to the Amber demo guide, source S01.","fit":"cover"}
hero: {"type":"image","src":"/competitive-intelligence-skill/hero.webp","alt":"A line links the 90-day audit log retention for P01 to the Amber demo guide, source S01.","fit":"cover","caption":"The demo table traces a retention period back to its source."}
links: {"code":"https://github.com/zvimeir/competitive-intelligence-skill","readme":"https://github.com/zvimeir/competitive-intelligence-skill#readme"}
featured: false
order: 5
longform: true
availability: repo
license: MIT
card: {"short": "A competitor table can look finished and be quietly wrong. I built an agent skill where every cell traces back to the evidence behind it."}
---

<p class="hook">Every founder knows the drill: you need a competitor table.</p>

It sounds simple. It isn't. You have to dig through hundreds of potential competitors, compare what they do with what you do, work out whether you're actually different, check how mature they are, learn who their customers are, and so on. That alone can eat a week... and six months later the whole market looks different.

## The real danger isn't the week. It's the cell that says "No".

Time is the cost you can see. The one you can't see is a table that looks finished and is quietly wrong. Every wrong cell is a small step from what someone saw to what they wrote:

- The feature isn't in the docs, so the table says **No**.
- A company's logo is on the vendor's site, so it counts as a **customer**.
- A startup raised a big round, so it must be **mature**.
- The enterprise edition has the feature, so the basic plan gets the credit too.

Each one feels reasonable on its own. Together they point you at a gap in the market that isn't there, and the decision built on that table inherits every one of them.

So I built a tool that lets my agent research my competitors in depth, safely, and surface exactly what matters.

**First, the agent learns your business.** A single context file sets out the decision the research should support, the customer problem, the target segments and the market scope. Where something is missing, the agent interviews you.

At its center is the target product: the workflows, outcomes and capabilities you're aiming for. Planned capabilities are marked as planned, the current product is described separately, and each initial assumption records what would overturn it.

<div class="beat stacked">
<p>From that come the comparison dimensions. Each one has a definition, the evidence needed to mark it, a unit, and what the target product is expected to deliver. The dimensions become the columns of the competitor table.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/capabilities.webp" alt="Capabilities table comparing SAML sign-in support and audit retention days, with Yes, Partial, No and Unknown values" width="1000" height="390" loading="lazy" /><figcaption>Comparison dimensions defined per project</figcaption></figure>
</div>
<div class="beat stacked">
<p><strong>In depth.</strong> The agent maps the market by customer problem, use case, buyer terminology and category, across every language and region in scope. Every company you approve gets a record: ownership, maturity, products and customers, without mistaking a demo or a trial for a customer.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/companies.webp" alt="Companies table with company ID, name, research status and record path" width="1000" height="390" loading="lazy" /><figcaption>A record for every company</figcaption></figure>
</div>
<div class="beat stacked">
<p>Each product and version is checked against the dimensions on its own, so one edition's feature is never credited to another.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/products.webp" alt="Products table linking product IDs and versions to company IDs" width="1000" height="390" loading="lazy" /><figcaption>Products by company and version</figcaption></figure>
</div>
<div class="beat stacked">
<p><strong>Safely.</strong> Every competitor finding rests on a public source with a direct link. Facts, vendor claims and inferences are kept apart, and what can't be found is marked "Unknown", not "No".</p>
<figure class="shot"><img src="/competitive-intelligence-skill/sources.webp" alt="Sources table linking each product to a source ID, title and URL" width="1000" height="390" loading="lazy" /><figcaption>Sources per product (demo data, all fictional)</figcaption></figure>
</div>

The traps above are written into the skill as a checklist. For each one, the agent has to name the fact it actually observed, the extra claim it is tempted to make, and the direct evidence that would connect the two. If that evidence is missing, the conclusion is narrowed or marked unknown. "Not publicly found" is allowed, but only after a targeted search, and it can never become "No" on its own.

## The agent argues against you

The part of competitor research you most want to hear is where you're different. That is exactly where the skill is hardest on you.

> A differentiator only counts once someone has tried to disprove it.

Before the agent presents an advantage of the target product, it hunts for evidence that a competitor already delivers the same outcome: under synonyms, through substitute workflows and add-ons, in other editions and older versions, in independent sources. It records what it searched and what it found. When the evidence disagrees, the advantage is narrowed or dropped. By the end, each initial assumption is marked as supported, narrowed, overturned or unresolved.

## Judgment stays with you

Some questions shouldn't be settled by an agent. When the evidence leaves a real judgment call, the agent opens a numbered review item with the source, what to check and why it matters, and keeps working with a cautious provisional value. When you answer, it applies the answer back to the records, the table and the report, and notes what changed.

The table itself is never edited by hand. The Markdown records hold the evidence, and a sync script rebuilds the tables from them, so every cell can be traced back to a record and a source.

You stay in control throughout: before fully researching any new competitor, the agent shows you the candidates and waits for your approval. And when the market shifts, you ask it to refresh the project. It rechecks stale records, launches, versions, pricing and ownership, and updates the conclusions.

<aside class="cta-box">
<p><strong>The tool is open source.</strong> Copy one folder into Claude Code, Codex or another agent, and start a research project.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/competitive-intelligence-skill">View the code on GitHub ↗</a>
</aside>
