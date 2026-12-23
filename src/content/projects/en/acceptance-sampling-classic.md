---
slug: "acceptance-sampling-classic"
title: "Acceptance Sampling Classic"
summary: "A Python teaching tool for designing acceptance sampling plans with AQL, LQL and operating characteristic curves."
pitch: "How many items do you need to inspect before you accept a whole lot?"
role: "[Placeholder]"
stack: [{"name":"Python","why":"Sampling plan tool"}]
variant: "tool"
domain: ["industrial-eng","education"]
tech: ["python"]
status: "open-source"
year: null
cover: {"src":"/oc.svg","alt":"Two curves with AQL and LQL marked"}
hero: {"type":"image","src":"/oc.svg","alt":"Two curves with AQL and LQL marked","caption":"Operating characteristic curves for sampling plans"}
links: {"code":"https://github.com/zvimeir/acceptance-sampling-classic","readme":"https://github.com/zvimeir/acceptance-sampling-classic#readme"}
featured: false
order: 5
longform: true
---

<p class="hook">A lot of thousands of products arrives. How many do you open before you decide?</p>

Inspecting every item can be expensive, slow, or even destroy the product. Acceptance sampling inspects a sample and decides for the whole lot.

A plan comes down to two numbers: how many items to inspect, and how many defects you can still accept. The hard part is choosing them.

The classic method goes through lookup tables. The original version of this project read them from two Excel files, which meant fixed file paths, and only the risk values that happened to be in the table.

> So I rebuilt it without the tables.

<div class="beat stacked">
<p>You enter four numbers: the acceptable quality level, the limiting quality level, and the two risks. The tool returns the sample size and the acceptance number.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/plan.webp" alt="Sampling plan table: AQL 1%, LQL 6%, operating ratio 6.0, sample size 86, acceptance number 2" width="1000" height="219" loading="lazy" /><figcaption>A plan for AQL 1% and LQL 6% (example input)</figcaption></figure>
</div>
<div class="beat stacked">
<p>It does not hide the compromise. The actual risks appear next to the targets, and either one can exceed its target. In this example, both do.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/risks.webp" alt="Risk comparison: producer's risk 5.64% against a 5% target, consumer's risk 11.18% against a 10% target" width="1000" height="276" loading="lazy" /><figcaption>Target vs. actual risk</figcaption></figure>
</div>
<div class="beat stacked">
<p>Every step is visible. The tool checks each candidate sample size and picks the one whose risk ratio is closest to the requested ratio, as in the original course method.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/candidates.webp" alt="Candidate plans table for sample sizes 81 to 89, with actual alpha, actual beta and their ratio" width="1000" height="675" loading="lazy" /><figcaption>Candidate sample sizes</figcaption></figure>
</div>
<div class="beat stacked">
<p>The library also returns the operating characteristic curve: the chance of accepting a lot at each defect rate.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/curve.webp" alt="Operating characteristic curve for n = 86, Ac = 2, with acceptance of 94.36% at AQL 1% and 11.18% at LQL 6%" width="1000" height="520" loading="lazy" /><figcaption>Probability of acceptance by defect rate</figcaption></figure>
</div>

> Deliberately not the shortest solver.

Modern statistical software can calculate a plan more directly. This tool keeps the classical sequence, from the operating ratio to the acceptance number and the Poisson check, because the goal is to show how the method works, not only to return two numbers.

The table values are now calculated with SciPy, so any pair of risks works. A separate tab explains the method in plain language. The scope is intentionally narrow: single sampling for attributes, with tests that check the results against closed-form values.

<aside class="cta-box">
<p><strong>The code is open under the MIT license.</strong> It runs as a desktop app with Python 3.10 or later, or as a library.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/acceptance-sampling-classic">View the code on GitHub ↗</a>
</aside>
