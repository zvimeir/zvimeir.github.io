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

<p class="hook">Ask an AI agent to compare competitors, and you get a confident table.</p>

But where did each "Yes" come from? A feature missing from the documentation quietly becomes "No". A vendor's promise becomes a fact. A feature of one edition is credited to another.

So I wrote a skill that gives research agents a method: map the market, research each competitor from public sources, and test where the target product might really differ.

<div class="beat stacked">
<p>Every company gets its own Markdown record, and the table points to it, together with its research status.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/companies.webp" alt="Companies table with company ID, name, research status and record path" width="1000" height="390" loading="lazy" /><figcaption>Company records</figcaption></figure>
</div>
<div class="beat stacked">
<p>Products and versions are tracked separately and linked to their company, so one version's feature is not credited to another.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/products.webp" alt="Products table linking product IDs and versions to company IDs" width="1000" height="390" loading="lazy" /><figcaption>Products by company and version</figcaption></figure>
</div>
<div class="beat stacked">
<p>Capabilities are compared on dimensions you define for each project. "Unknown" is a valid answer, and "not publicly found" can never become "No".</p>
<figure class="shot"><img src="/competitive-intelligence-skill/capabilities.webp" alt="Capabilities table comparing SAML sign-in support and audit retention days, with Yes, Partial, No and Unknown values" width="1000" height="390" loading="lazy" /><figcaption>Project-defined capability dimensions</figcaption></figure>
</div>
<div class="beat stacked">
<p>And every product leads back to its sources, with a title and a direct link.</p>
<figure class="shot"><img src="/competitive-intelligence-skill/sources.webp" alt="Sources table linking each product to a source ID, title and URL" width="1000" height="390" loading="lazy" /><figcaption>Sources per product (demo data, all fictional)</figcaption></figure>
</div>

> The agent has to stop and ask.

Before full research on any new competitor, the agent presents the candidates and waits for explicit approval. Before it claims a differentiator, it has to search for evidence that a competitor already delivers the same outcome.

A list of inference traps sets what each piece of evidence does not prove. A demo is not a sale, and a roadmap is not a shipped product. The Markdown records are the source of truth, and a script rebuilds the table from them, as XLSX or as CSV. The research stays in your project folder.

<aside class="cta-box">
<p><strong>The skill is open source.</strong> Copy one folder into Claude Code, Codex or another agent, and start a research project.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/competitive-intelligence-skill">View the code on GitHub ↗</a>
</aside>
