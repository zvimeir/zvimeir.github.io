---
slug: "competitive-intelligence-skill"
title: "Competitive Intelligence Skill"
summary: "A skill for AI agents that grounds competitor research in evidence and makes comparisons easier to check."
pitch: "A competitor table where every cell can be traced back to its evidence."
role: "[Placeholder]"
stack: [{"name":"Placeholder","why":"Technology details pending confirmation"}]
variant: "tool"
domain: ["ai-tools","research"]
tech: []
status: "open-source"
year: null
cover: {"src":"/competitive-intelligence-skill/hero.webp","alt":"A line links the 90-day audit log retention for P01 to the Amber demo guide, source S01.","fit":"cover"}
hero: {"type":"image","src":"/competitive-intelligence-skill/hero.webp","alt":"A line links the 90-day audit log retention for P01 to the Amber demo guide, source S01.","fit":"cover","caption":"The demo table traces a retention period back to its source."}
links: {"code":"https://github.com/zvimeir/competitive-intelligence-skill","readme":"https://github.com/zvimeir/competitive-intelligence-skill#readme"}
featured: false
order: 4
longform: true
---

<p class="hook">Every founder knows the drill: you need a competitor table.</p>

It sounds simple. It isn't. You have to dig through hundreds of potential competitors, compare what they do with what you do, work out whether you're actually different, check how mature they are, learn who their customers are, and so on. That alone can eat a week... and six months later the whole market looks different.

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

> A differentiator only counts once someone has tried to disprove it.

Before the agent presents an advantage of the target product, it hunts for evidence that a competitor already delivers the same outcome: under synonyms, in other editions, in independent sources. When the evidence disagrees, the advantage is narrowed or dropped. By the end, each initial assumption is marked as supported, narrowed, overturned or unresolved.

You stay in control throughout: before fully researching any new competitor, the agent shows you the candidates and waits for your approval. And when the market shifts, you ask it to refresh the project. It rechecks stale records, launches, versions, pricing and ownership, and updates the conclusions.

<aside class="cta-box">
<p><strong>The tool is open source.</strong> Copy one folder into Claude Code, Codex or another agent, and start a research project.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/competitive-intelligence-skill">View the code on GitHub ↗</a>
</aside>
