---
slug: "israel-bird-guide"
title: "Israel Bird Guide"
summary: "A live field guide for birders looking up the birds of Israel on the web."
pitch: "A wedding gift that became an observation book and a site with a page for every bird in Israel."
role: "I conceived it, set the goal, the requirements and the quality bar, reviewed every version and decided what stayed and what went. Agents did the data collection and the building."
stack: [{"name": "Astro", "why": "Site generation"}, {"name": "Leaflet", "why": "Maps"}, {"name": "ONNX Runtime Web", "why": "Running models in the browser"}]
variant: "product"
domain: ["web"]
tech: [astro, leaflet, onnx]
status: "live"
year: null
logo: "/israel-bird-guide-logo.png"
cover: {"src":"/birding/card.webp","alt":"Home page of the Israel Bird Guide site, with a hoopoe photo and species search"}
hero: {"type":"image","src":"/israel-bird-guide-home.webp","alt":"Home page of the Israel Bird Guide site, with a hoopoe photo and species search","fit":"cover","caption":"The home page of israelbirdguide.com"}
links: {"demo":"https://israelbirdguide.com/"}
featured: false
order: 3
longform: true
devStatus: live
availability: site
tier: "core"
card: {"eyebrow": "End-to-end product", "meta": "Live site · israelbirdguide.com", "short": "The bird journal I wanted to give my wife didn't exist. So I made one, and a live field guide with a page for every bird in Israel.", "problem": "I wanted to give my wife an observation journal of Israel's birds as a wedding gift. It didn't exist, and I'm not a birder.", "built": "A printed observation journal and a site with a page for each of 600 birds, photo ID that works without reception, and a map of birding sites. I set the product and the quality bar; agents collected the data and built it.", "value": "On 170 photos taken in Israel, photo ID named the right species first in 80% of them. The site is live and in use."}
---

<p class="hook">The wedding gift I wanted to give my wife did not exist.</p>

I wanted to give her an observation journal for the birds of Israel. Around the world, that is a very common thing. Here, to my surprise, there simply was no such journal.

There was just one small problem: I am not a birder.

I am someone who loves solving problems. So I took it personally.

I set up an agent system. Not a chat where you ask a question and get an answer: each agent gets a task, rules and a quality bar from me, works on its own, sometimes for hours, and hands the result back for me to review. Here the agents collected data on all the birds of Israel, and a design system turned it into book pages.

I went through the first version and stopped at the albatross: a seabird that reached Israel only because the wind blew it here.

That is when I understood what I was really building. Not a catalogue of every bird ever recorded in Israel, but a list of birds for my wife to go and see.

From then on, the question on every page was: can you actually see this bird here? 104 species seen in Israel only a handful of times came out, the albatross among them. Since I am not a birder, I asked the agent to set the cut-off and document every decision. Extinct species came out too, except the ostrich, which you can see at the Hai-Bar reserve. And every bird is shown in the plumage it wears in Israel, with labels for where to look: desert, fresh water, seashore.

One short visit to a print shop, and that is how the book was made.

> But a book has its limits.

So I decided to build a website that complements the book, and also stands on its own.

<figure class="shot" style="margin:32px 0"><div class="hero-media"><img src="/birding/video-poster.webp" alt="Video: A book wasn't enough. The printed field journal next to the site on a phone" width="1280" height="720" loading="lazy" decoding="async" /><button class="play" data-video="-vyUtOL7wfM" data-cc="en" aria-label="Play video: A book wasn't enough"><span>▶</span></button></div><figcaption>A day in the field with the site, in two minutes. Subtitles in English and Hebrew. <a href="https://youtu.be/-vyUtOL7wfM" target="_blank" rel="noopener">Watch on YouTube</a></figcaption></figure>

<div class="beat">
<p>A site where every bird found in Israel has its own page. For people heading out into the field to watch birds, and for people who do not yet know birds in depth.</p>
<figure class="phone"><img src="/birding/bird.webp" alt="The hoopoe page on the site, on a phone" width="260" height="427" loading="lazy" /><figcaption>The hoopoe page · Photo: <a href="https://commons.wikimedia.org/wiki/File%3AWiedehopf_mit_Futter_f%C3%BCr_die_Brut.jpg">Sven Damerow</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a></figcaption></figure>
</div>

Every page also has a "Did you know?". The agent brought facts that were correct but dry. For the swan it wrote: swans star in "Swan Lake" and in "The Ugly Duckling". True, and forgotten a second later.

So I wrote an example myself, three short stories: "The Ugly Duckling: a story about someone who did not know he was a swan", "When Zeus became a swan", and "Swan Lake: how a bird became a symbol of ballet". Almost the same information, except now there is a story in it.

That example became the guideline, but even after it, much of the result was bland. So all 600 birds were edited again. Whatever could not become a story was cut.

Photo identification did not work on the first try. Of four open models tested on 164 photos, the best got the first suggestion right on about three in four, and it failed exactly on similar-looking species, where help is needed most. We froze the idea.

The next day I came back to it, and the agent found that the good identification apps also look at the place and the month. Someone who photographs a crane in the Hula Valley in February has most likely seen a common crane. And we already had that data.

So the model's suggestions are now weighted by what is seen in the same area in the same month. I did not ask for perfect identification, only that users know exactly how accurate it is. In the final test, on 170 iNaturalist photos taken in Israel and uploaded after the model was trained, the correct species was the first suggestion in 80% of photos, and among the top five in 92%. Those are the numbers shown on the site.

<div class="beat">
<p>Saw a bird and took a picture? The site suggests an identification from the photo. And you can download the identification tools to your phone, so they work even without reception.</p>
<figure class="phone"><img src="/birding/photo-id.webp" alt="Photo ID: downloading the identification model to the phone" width="260" height="400" loading="lazy" /><figcaption>Photo ID, downloadable to your phone</figcaption></figure>
</div>

But the tool weighs tens of megabytes, and I did not want a site that dumps things on users without them knowing. So before the download it says what is downloaded, why, how big it is, and that the photo never leaves the phone. And you can delete it with one tap.

<div class="beat">
<p>Did not manage to take a picture? You can also identify the bird from a description of what you saw.</p>
<figure class="phone"><img src="/birding/identify.webp" alt="Form for identifying a bird by description" width="260" height="400" loading="lazy" /><figcaption>Identify by description</figcaption></figure>
</div>
<div class="beat">
<p>And out in the field, with no reception? Download the bird pages ahead of time, just like with Google Maps, and head out.</p>
<figure class="phone"><img src="/birding/offline.webp" alt="Button to download all the birds of a birding site to the phone" width="260" height="373" loading="lazy" /><figcaption>Bird pages for the field</figcaption></figure>
</div>
<div class="beat">
<p>There is also a database of birdwatching observation spots.</p>
<figure class="phone"><img src="/birding/sites.webp" alt="The page of birding sites in Israel" width="260" height="253" loading="lazy" /><figcaption>Birding sites</figcaption></figure>
</div>

The first plan: a recommended site is a place with enough sightings. But sightings are recorded where the birders are, and Eilat has a lot of them, so almost every bird is recorded there a lot. Seeing storks there every year does not make it the best place to see storks. The fields near Camp Filon, south of Rosh Pina, are.

So a site is chosen by how much the bird stands out there compared with all the other birds recorded at that site, so that lots of birders alone are not enough, and also by flock size and whether it was recorded there across several years and by several observers.

I gave her the book, and she was moved and uses it. In the week of the wedding the site's home page was dedicated to her too, and today she and her friends use it as an app on their phones.

<aside class="cta-box">
<img src="/israel-bird-guide-logo.png" alt="" width="64" height="64" />
<p><strong>The site is open to everyone.</strong> Browse it, and even install it as an app on your phone.</p>
<a class="btn btn-primary" href="https://israelbirdguide.com/">Visit israelbirdguide.com ↗</a>
</aside>
