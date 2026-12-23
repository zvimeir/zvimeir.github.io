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
cover: {"src":"/ci.svg","alt":"A matrix comparing several competitors"}
hero: {"type":"image","src":"/ci.svg","alt":"A matrix comparing several competitors","caption":"An illustration of a competitor comparison"}
links: {"code":"https://github.com/zvimeir/competitive-intelligence-skill","readme":"https://github.com/zvimeir/competitive-intelligence-skill#readme"}
featured: false
order: 4
longform: true
---

<p class="hook">Every founder knows the drill: you need a competitor table.</p>

It sounds simple. It isn't. You have to dig through hundreds of potential competitors, compare what they do with what you do, work out whether you're actually different, check how mature they are, learn who their customers are, and so on. That alone can eat a week... and six months later the whole market looks different.

So I built a tool that lets my agent research my competitors in depth, safely, and surface exactly what matters.

<div class="beat stacked">
<p><strong>In depth.</strong> The agent maps the market by customer problem, use case and category, then opens a record for every company you approve: ownership, maturity, products and customers.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/companies.webp" alt="Companies table with company ID, name, research status and record path" width="1000" height="390" loading="lazy" /><figcaption>A record for every company</figcaption></figure>
</div>
<div class="beat stacked">
<p>Each product and version is researched on its own, against the capabilities you define for the project.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/products.webp" alt="Products table linking product IDs and versions to company IDs" width="1000" height="390" loading="lazy" /><figcaption>Products by company and version</figcaption></figure>
</div>
<div class="beat stacked">
<p><strong>Safely.</strong> Every claim rests on a public source with a direct link, and facts, vendor claims and inferences are kept apart.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/sources.webp" alt="Sources table linking each product to a source ID, title and URL" width="1000" height="390" loading="lazy" /><figcaption>Sources per product (demo data, all fictional)</figcaption></figure>
</div>
<div class="beat stacked">
<p>What can't be found is marked "Unknown". The agent doesn't guess "No".</p>
<figure class="shot"><img src="/competitive-intelligence-skill/capabilities.webp" alt="Capabilities table comparing SAML sign-in support and audit retention days, with Yes, Partial, No and Unknown values" width="1000" height="390" loading="lazy" /><figcaption>Capabilities on project-defined dimensions</figcaption></figure>
</div>

> Surfacing what matters: the differentiators.

Before the agent presents a differentiator, it hunts for evidence that a competitor already delivers the same outcome, and narrows or drops the advantage when the evidence says so. And before fully researching any new competitor, it shows you the candidates and waits for your approval.

When the market shifts, you ask the agent to refresh the project. It rechecks stale records, launches, versions, pricing and ownership, and updates the conclusions.

<aside class="cta-box">
<p><strong>The tool is open source.</strong> Copy one folder into Claude Code, Codex or another agent, and start a research project.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/competitive-intelligence-skill">View the code on GitHub ↗</a>
</aside>
