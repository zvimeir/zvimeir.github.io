---
slug: "wedding-invite-kit"
title: "Wedding Invite Kit"
summary: "Build a right-to-left wedding invitation without writing code, host it on GitHub Pages and share it by SMS."
pitch: "A phone-first wedding invitation, built without code and sent by text message."
role: "[Placeholder]"
stack: [{"name":"SMS","why":"Invitation delivery"}]
variant: "product"
domain: ["web"]
tech: ["sms"]
status: "open-source"
year: null
cover: {"src":"/wedding-invite-kit/hero.webp","alt":"An SMS to Maya links to a wedding invitation for Dana and Noam with reception and ceremony times on a phone.","fit":"cover"}
hero: {"type":"image","src":"/wedding-invite-kit/hero.webp","alt":"An SMS to Maya links to a wedding invitation for Dana and Noam with reception and ceremony times on a phone.","fit":"cover","caption":"Each guest gets a personal text with a link to the same invitation."}
links: {"code":"https://github.com/zvimeir/wedding-invite-kit","readme":"https://github.com/zvimeir/wedding-invite-kit#readme"}
featured: false
order: 3
longform: true
---

<p class="hook">Today, a wedding invitation arrives on the phone.</p>

Couples who write in Hebrew need a right-to-left layout, a page that opens well on any phone, and a way to get the link to every guest. Most of them do not write code.

So I built a kit in three parts: a builder, an invitation site, and an SMS tool.

You open the builder in the browser and fill in the details. The preview updates as you type, and the invitation is in Hebrew by default, with English as an option.

The invitation is a static site. GitHub Pages hosts it for free from a public repository, with no server and no domain to buy.

Guests see the date, the reception and ceremony times and the venue. One tap opens directions in Waze, another adds the event to the calendar, and a third opens a ready WhatsApp message to confirm attendance.

> And then the link has to reach everyone.

The SMS tool runs on your own computer. It reads the guest list from a spreadsheet, inserts each guest's name into the message, and before sending shows the number of recipients, duplicates, invalid numbers and the estimated cost.

It starts in simulation, so you can practise without sending or paying. A real send goes through a provider you choose, from five supported ones, after a test message to yourself. If some messages fail, you can retry only those.

> What stays private.

The guest list and the provider keys stay on your computer and never go into the repository. The invitation page asks search engines not to list it. The guide is written for people with no technical background, and even suggests handing it to an AI assistant for step-by-step help.

<aside class="cta-box">
<p><strong>The kit is open source under the MIT license.</strong> Download it, build your invitation, and publish it for free.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/wedding-invite-kit">View the code on GitHub ↗</a>
</aside>
