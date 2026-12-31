---
slug: "acceptance-sampling-classic"
title: "Acceptance Sampling Classic"
summary: "A Python teaching tool that designs an acceptance sampling plan and shows the classical method step by step."
pitch: "I told the lecturer it could be done in Python. She said: do it end to end, and you get 100."
role: "[Placeholder]"
stack: [{"name":"Python","why":"Sampling plan tool"}]
variant: "tool"
domain: ["industrial-eng","education"]
tech: ["python"]
status: "open-source"
year: null
cover: {"src":"/acceptance-sampling-classic/hero.webp","alt":"A sample of 86 items with two defects highlighted beside an acceptance probability curve marked at AQL and LQL"}
hero: {"type":"image","src":"/acceptance-sampling-classic/hero.webp","alt":"A sample of 86 items with two defects highlighted beside an acceptance probability curve marked at AQL and LQL","fit":"cover","caption":"Inspect a sample, decide for the whole lot"}
links: {"code":"https://github.com/zvimeir/acceptance-sampling-classic","readme":"https://github.com/zvimeir/acceptance-sampling-classic#readme"}
featured: false
order: 2
longform: true
availability: repo
license: MIT
card: {"short": "A whole course on a process that is the same every time. My lecturer dared me, so I wrote a Python tool that designs a sampling plan end to end."}
---

<p class="hook">"It's just a uniform process you can do in Python. It doesn't need a whole course."</p>

In my B.Sc. in Industrial Engineering & Management, the statistical quality assurance course spent almost all of its time on acceptance sampling. I kept telling the lecturer the same thing: this is one uniform process, the same steps every time, and it can be done in Python code.

She answered with a challenge. If I wrote Python code that runs the whole process end to end, I would get 100 in the course.

This project is what I wrote to meet that challenge.

## The question the course is about

A lot of tens of thousands of products arrives. How many do you need to inspect to decide on all of them?

Inspecting every item is expensive and slow, and sometimes the inspection destroys it. Acceptance sampling inspects a sample and uses it to accept or reject the whole lot.

### What if the sample gives the wrong impression?

Say we inspect 86 items. We accept the lot if we find at most two defective items. If we find three or more, we reject the whole lot. That gives us a sample size (**n**) of 86 and an acceptance number (**Ac**) of 2.

Even when only 1% of the lot is defective, we might pick three or more defective items. In this example, 1% is the quality we consider acceptable (**AQL**). The chance of rejecting a lot at that level is the **producer's risk**.

Now suppose 6% of the lot is defective. That's the quality we consider poor (**LQL**). We might still find just two defective items, or fewer. The chance of accepting that lot is the **consumer's risk**.

<div class="beat stacked">
<p>Why not play it safe and allow only one? The chance of accepting a poor lot drops to 3.54%. But now we reject more than one in five good lots.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/cutoff.webp" alt="With 86 inspected, raising Ac from 1 to 2 to 3 lowers producer’s risk from 21.29% to 5.64% to 1.16% and raises consumer’s risk from 3.54% to 11.18% to 24.33%." width="1000" height="500" loading="lazy" /><figcaption>Same sample size, three different cutoffs. Shorter bars mean fewer wrong decisions.</figcaption></figure>
</div>

<div class="beat stacked">
<p>What if we keep the cutoff at two and inspect more items? We have more chances to find a third defective item, even in a good lot.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/sample-size.webp" alt="For samples of 81, 86 and 89 with Ac fixed at 2, producer’s risk rises from 4.89% to 5.64% to 6.12%. Consumer’s risk falls from 13.69% to 11.18% to 9.88%." width="1000" height="500" loading="lazy" /><figcaption>With the same cutoff, a larger sample makes rejection more likely at both quality levels.</figcaption></figure>
</div>

So how many should we inspect? Picking a number by feel leaves out half the question. We need to decide how often we can afford each mistake, then check both risks together.

## End to end, in code

The challenge was the whole process, from the inputs to a finished plan, with no step done by hand. The classical method finds the answer in two lookup tables, and my first version read them from two Excel files.

It worked, but the code depended on file paths on one computer, and you could only enter risk values that happened to be in the table. Above all, there was no way to see where the numbers in the table came from.

> So I rebuilt it: every value that used to come from a table is now calculated from the equation behind it.

<div class="beat stacked">
<p>You enter four numbers: the acceptable quality level (AQL), the limiting quality level (LQL), the producer's risk and the consumer's risk. The tool returns the sample size and the acceptance number.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/plan.webp" alt="Sampling plan table: AQL 1%, LQL 6%, operating ratio 6.0, sample size 86, acceptance number 2" width="1000" height="219" loading="lazy" /><figcaption>A plan for AQL 1% and LQL 6% (example input)</figcaption></figure>
</div>
<div class="beat stacked">
<p>The steps of the method are the same as in the course; only the table lookup is replaced by a Poisson calculation. The tool checks every candidate sample size and picks the one whose risk ratio is closest to the requested ratio.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/candidates.webp" alt="Candidate plans table for sample sizes 81 to 89, with actual alpha, actual beta and their ratio" width="1000" height="675" loading="lazy" /><figcaption>Candidate sample sizes</figcaption></figure>
</div>
<div class="beat stacked">
<p>That selection rule can miss the targets, so the tool shows the actual risk next to each target. In this example both are exceeded, and the page says so.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/risks.webp" alt="Risk comparison: producer's risk 5.64% against a 5% target, consumer's risk 11.18% against a 10% target" width="1000" height="276" loading="lazy" /><figcaption>Target vs. actual risk</figcaption></figure>
</div>
<div class="beat stacked">
<p>The library also calculates the operating characteristic curve: the chance of accepting a lot at each defect rate.</p>
<figure class="shot"><img src="/acceptance-sampling-classic/curve.webp" alt="Operating characteristic curve for n = 86, Ac = 2, with acceptance of 94.36% at AQL 1% and 11.18% at LQL 6%" width="1000" height="520" loading="lazy" /><figcaption>Probability of acceptance by defect rate</figcaption></figure>
</div>

In the end, my course teammates told me it wasn't fair for me to get 100 alone while the rest of the group got a lower grade for the assignment. So I did the work and asked to be graded together with everyone. We got 96.

## Built to teach, not only to answer

Once it worked, I chose to publish it as a learning project. I wanted any student who meets this topic, including one who doesn't yet understand the material, to be able to use it to see what they need to do, follow the process, understand the tools and get the idea behind them.

> Deliberately not the shortest solver.

Modern statistical software can calculate a sampling plan more directly. This tool keeps the classical sequence, from the operating ratio through the acceptance number to the Poisson check, because the goal is not only to return two numbers but to explain how the method works.

That is why the interface has two tabs. One calculates the plan and shows the full calculation path. The other explains the concepts in plain language for students meeting the topic for the first time.

The scope is intentionally narrow: single sampling for attributes. Automated tests check the results against a closed-form solution and an independent solution of the probability equation.

<aside class="cta-box">
<p><strong>The code is open under the MIT license.</strong> It runs as a desktop app with Python 3.10 or later, or as a library.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/acceptance-sampling-classic">View the code on GitHub ↗</a>
</aside>
