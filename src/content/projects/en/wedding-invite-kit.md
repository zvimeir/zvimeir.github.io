---
slug: "wedding-invite-kit"
title: "Wedding Invite Kit"
summary: "An open kit for a wedding guest page and your own SMS sending: build the page without code, connect any supported provider, send what you want."
pitch: "I needed to send my wedding guests messages the RSVP service couldn't. So I built my own."
role: "[Placeholder]"
stack: [{"name":"HTML/CSS/JavaScript","why":"Static guest page and no-code builder"},{"name":"GitHub Pages","why":"Free hosting with no server"},{"name":"Python","why":"Local SMS tool, standard library only"},{"name":"SMS providers","why":"019, Inforu, Twilio, sms4free and Vibrate"}]
variant: "product"
domain: ["web"]
tech: ["javascript","html-css","python","sms"]
status: "open-source"
year: null
cover: {"src":"/wedding-invite-kit/hero.webp","alt":"An SMS to Maya links to a wedding invitation for Dana and Noam with reception and ceremony times on a phone.","fit":"cover"}
hero: {"type":"image","src":"/wedding-invite-kit/hero.webp","alt":"An SMS to Maya links to a wedding invitation for Dana and Noam with reception and ceremony times on a phone.","fit":"cover","caption":"Each guest gets a personal text with a link to the same guest page (sample data)."}
links: {"code":"https://github.com/zvimeir/wedding-invite-kit","readme":"https://github.com/zvimeir/wedding-invite-kit#readme"}
featured: false
order: 4
longform: true
availability: repo
license: MIT
card: {"short": "The RSVP service could only send its own texts to our guests. I built my own guest page and SMS sender, then opened it as a no-code kit."}
---

<p class="hook">The RSVP company was talking to my wedding guests in its words, not mine.</p>

When we got married, an RSVP service handled the messages to our guests. It could only send its own default texts, and I had things to tell our guests that those texts didn't say. So I built my own guest page and my own way to text the guests. Then I opened it to anyone planning a wedding, and made it something an AI agent can reshape on request.

## The problem: someone else's template, your guests

An RSVP service is a template. It decides what the messages say and which messages go out. The default messages didn't quite say what I wanted, and I needed to send our guests more messages than the service offered.

There was no setting for that. What our guests read about our wedding was exactly what I wanted to control, and exactly what I couldn't change.

## The fix: a page and a sender of my own

<div class="beat">
<p>So I built the two pieces myself. First, a landing page for our guests, with everything they needed in one link: the times, the venue, directions and the calendar.</p>
<figure class="phone"><img src="/wedding-invite-kit/guest-page.webp" alt="Guest page on a phone: Dana and Noam, the date, reception, ceremony and end times, the venue and address, and buttons for Waze, Google Maps and the calendar" width="260" height="507" loading="lazy" /><figcaption>The guest page on a phone (sample data)</figcaption></figure>
</div>

Second, a small system that texts that link, or anything else, to each guest by name, through an SMS provider I connect to directly.

It didn't replace the RSVP service. It worked alongside it, and I could finally send what I needed, when I needed it.

> It was a small project for one wedding. Then I opened it to everyone.

## Opening it: making it work for people who don't code

Code that works for me is not a kit for someone else. Every decision after that point was about the couple who will never open a terminal willingly.

<div class="beat stacked">
<p><strong>No code to build the page.</strong> The guest page is built in a form in the browser. The preview updates as you type, and you download one settings file.</p>
<figure class="shot"><img src="/wedding-invite-kit/builder.webp" alt="The builder: Hebrew form fields for names, headline and message on the right, and a live preview of the invitation on the left" width="1000" height="781" loading="lazy" /><figcaption>The builder: fill in the form and watch the preview (sample data)</figcaption></figure>
</div>

The guide is written for people with no technical background, and starts by suggesting you hand it to an AI assistant and ask for one step at a time.

**No cost to host.** The guest page is a static site, so GitHub Pages hosts it for free from a public repository. There is no server to run and no domain to buy. The tradeoff is that the page is public, which shaped the next decision.

**The guest list never leaves your computer.** The page and its details are public. The guest list, the provider keys and the send log stay local and never go into the repository. The guide has a table of exactly what is public and what isn't, and the page asks search engines not to list it.

**A text to hundreds of people can't be taken back.** This is the part I treated most carefully. The SMS tool starts in simulation, so you can practise the whole flow without sending or paying.

<div class="beat stacked">
<p>Before a real send, it shows the number of recipients, duplicates, invalid numbers, message segments and the estimated cost.</p>
<figure class="shot"><img src="/wedding-invite-kit/sms-review.webp" alt="The SMS tool in simulation mode: a message with a name placeholder, a guest file with 12 rows, and a review showing 10 recipients, 1 invalid row, 1 duplicate, 20 SMS segments and an estimated cost of ILS 1.60" width="780" height="1040" loading="lazy" /><figcaption>The review before sending (simulation, made-up guest list)</figcaption></figure>
</div>
<div class="beat stacked">
<p>You send a test to your own phone first. Only then do you type a confirmation word to send to the whole list.</p>
<figure class="shot"><img src="/wedding-invite-kit/sms-send.webp" alt="The test step checked in simulation, and the send step that needs a typed confirmation word, with the result: 10 simulated, 0 failed, 0 unclear" width="780" height="535" loading="lazy" /><figcaption>Test first, then a typed confirmation. Here the whole run is a simulation.</figcaption></figure>
</div>

**Bring your own provider.** You open an account with the SMS provider and pay it directly, at its rates. The kit supports five: 019, Inforu, Twilio, sms4free and Vibrate. Nothing goes through me.

## Then I handed it to an agent

A form only goes as far as the fields I thought of. Every couple will want something I didn't plan: other colours, another mood, a section that isn't there.

So the page is built to be edited by an AI agent. You give it the page's folder, describe what you want, and it returns the changed files. The kit comes with a ready prompt that tells the agent what it must not break: the file structure, the Hebrew and English directions, accessibility, the calendar, maps and RSVP buttons, and the request not to be indexed. Inside those limits, the agent can make any change you ask for, not only the ones I built in.

## What's in the kit

- **A builder.** A form in the browser that creates the guest page. Hebrew and right to left by default, with an English option.
- **A guest page.** The date, reception and ceremony times and the venue. One tap opens Waze or Google Maps, one adds the event to the calendar, one opens a ready WhatsApp message to confirm attendance. Optional sections add a gallery, gift links for bit and PayBox, and your own text blocks.
- **An SMS tool.** A small app on your computer that reads the guest list from a CSV or Excel file and sends each guest a personal message.

### How it works

The builder and the guest page share the same rendering code, so the preview is exactly what guests will see. All the details live in one `config.json` file next to the page.

In the SMS tool you write the message and put `{name}` where the guest's name should go. The tool counts message segments the way Hebrew texts are billed, so you see in advance when a message will split into parts and cost more. Every attempt is written to a local log. If some messages are rejected, you can retry only those. A result the provider didn't confirm is marked unclear rather than failed, and the guide says to check it against the log and the provider account before sending again.

Adding a provider is one small class in the code, with the steps documented in the guide.

## What building it taught me

**Add, don't replace.** The kit doesn't compete with the RSVP service. It fills the gap next to it, so you can keep whatever service you already use.

**The irreversible step gets the most design.** The page can be fixed after it's published. A text to the whole list cannot. Simulation, a test to yourself and a typed confirmation all sit in front of that one button.

**A template plus an agent beats a bigger template.** Instead of adding more options to the form, I made the page safe for an agent to change, and wrote down what it must keep.

## Tools

- **HTML, CSS and JavaScript** for the builder and the guest page, with no build step and no outside dependencies.
- **GitHub Pages** for free hosting.
- **Python** for the local SMS tool, using the standard library. Reading Excel files needs one optional package.
- **SMS provider APIs** for sending, through an account you open with the provider.

The code includes a self-test for the message processing, and runs on Windows and Mac with Python 3.10 or later.

<aside class="cta-box">
<p><strong>The kit is open source under the MIT license.</strong> Download it, build your guest page, publish it for free and send your own messages.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/wedding-invite-kit">View the code on GitHub ↗</a>
</aside>
