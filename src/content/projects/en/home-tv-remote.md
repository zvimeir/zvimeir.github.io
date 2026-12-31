---
slug: "home-tv-remote"
title: "The Home TV and the Phone Remote"
summary: "An old smart TV, a family that mostly watches episodes, and a remote that made getting to the episode the hard part. So I made my phone the remote."
pitch: "The TV was fine. Getting to the episode wasn't. Now I just ask for it."
role: "[Placeholder]"
stack: [{"name":"Raspberry Pi 4","why":"A small box behind the TV"},{"name":"Phone web app","why":"The remote"},{"name":"Python","why":"The server on the Pi, the part that opens apps, and the check on every plan"},{"name":"JavaScript","why":"The phone remote and a small extension in the TV browser"}]
variant: "tool"
domain: ["hardware","ai-tools"]
tech: ["python","javascript"]
status: "live"
year: null
cover: {"src":"/home-tv-remote/hero.webp","alt":"Illustration: a phone acting as a remote sends requests to a Raspberry Pi, which sends picture and sound to the TV over one HDMI cable and fixes itself when the sound drops.","fit":"cover"}
hero: {"type":"image","src":"/home-tv-remote/hero.webp","alt":"Illustration: a phone acting as a remote sends requests to a Raspberry Pi, which sends picture and sound to the TV over one HDMI cable and fixes itself when the sound drops.","fit":"cover","caption":"Ask from the phone, see it on the TV."}
links: {}
featured: false
order: 8
longform: true
devStatus: inUse
card: {"short": "The TV was fine; getting to the episode wasn't. A small box behind the screen and my phone as the remote: I ask for a show, and it starts playing."}
---

<p class="hook">The TV in our living room is a "smart" TV from another decade. The screen is fine. Its apps stopped updating long ago.</p>

The obvious fix was a new TV. But when I looked at what actually bothered us, it wasn't the screen. It was getting to what we wanted to watch.

<!-- Story video (self-hosted). A YouTube embed can replace or sit next to this <video> later, in this same figure. -->
<figure class="shot" style="margin:32px 0"><video controls preload="metadata" playsinline poster="/home-tv-remote/story-video-poster.webp" width="1920" height="1080" aria-label="Video: The Home TV and the Phone Remote" style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--border);background:#000"><source src="/home-tv-remote/story-video-en.mp4" type="video/mp4" /><track kind="subtitles" src="/home-tv-remote/story-video.en.vtt" srclang="en" label="English" default /><track kind="subtitles" src="/home-tv-remote/story-video.he.vtt" srclang="he" label="עברית" /></video><figcaption>The story in under two minutes. Subtitles in English and Hebrew. <a href="https://youtu.be/ptOAFK8BxBo" target="_blank" rel="noopener">Watch on YouTube</a></figcaption></figure>

## What was actually wrong

At home we mostly watch the Israeli channels, Kan 11, 12 and 13, as episodes that already aired. Live TV is for finals and competitions. So most evenings start the same way: find the show, the season, the episode. On a TV remote that means arrows, menus, and spelling a show's name one letter at a time on an on-screen keyboard, in Hebrew.

I didn't need a smarter TV. I needed to get to the episode without the fight.

## What I built

I kept the TV and replaced what's inside it: a small box now sits behind it on a single cable. Then I turned my phone into the remote.

<div class="beat">
<p>It has the usual buttons, but what matters is what a normal remote can't do. I type in Hebrew or English straight into whatever is open on the TV. The screen works as a touchpad for websites that were never meant for a remote. And a row at the bottom opens my own pages, like my book list or a bird identifier, full screen with one tap.</p>
<figure class="phone"><img src="/home-tv-remote/phone-remote.webp" alt="The remote on a phone, in Hebrew: a connected indicator, Remote, Agent and Build tabs, a touchpad with a keyboard button, arrow keys with OK, back, home and play/pause, a return-to-Stremio button, a volume slider at 29%, a row of TV apps and a row of my own pages such as books and a bird identifier" width="260" height="772" loading="lazy" /><figcaption>The remote on my phone. It controls the TV through the Pi. The app is in Hebrew.</figcaption></figure>
</div>

There's also a tab where I ask for design changes to the remote or to the TV's home screen. Every change is saved as a version. "Undo last change" takes it back, a second tap brings it back again, and a change to the TV waits until nobody is watching.

So far, most changes came the plain way: I ask in a message to [my agent system](/projects/agent-system/). On December 24 I asked, by voice, for a row of my own pages. That evening it was on my phone, but mixed in with the TV apps and without icons. The phone was still running an old copy of the remote's code. Once that was fixed, it became its own row, the one in the screenshot.

## Just ask for it

The part I use most is a tab where I simply ask. I type or say "open YouTube and search for country music", or a show with a season and an episode. It opens the right app, goes there, and checks that it actually started playing.

It also knows what's on screen. Early on I asked "does this series have a dubbed second season?" and it answered that it didn't know what I was watching. Now it sees what's playing and answers about that.

## What the model is allowed to do

The language model only writes a short plan. The remote checks all of it before running a single step. A plan has at most 12 steps, and each step must come from a closed list: go home, press a key, set the volume, mute, turn the TV on or off, open an app from the installed list, search YouTube, open a link, play a show, or answer in words. Links open only on six sites: YouTube, Kan, Mako, 13tv, Stremio and Wikipedia. If anything in the plan falls outside that list, nothing runs.

Whether playback started is something the Pi checks for itself. On YouTube and Kan it looks for an active audio stream from the browser three times in a row, three seconds apart (an ad counts too). When an episode goes to Kodi, it asks Kodi whether that video is actually moving. If a check fails, the phone shows the stage where it stopped: search, season, episode or playback.

<figure class="shot" style="margin:32px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 472" role="img" aria-labelledby="tvet tved" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;font-family:inherit"><title id="tvet">How a request becomes playback on the TV</title><desc id="tved">A request from the phone goes to the language model, which only writes a short plan. Code checks the whole plan: up to 12 steps, each from a closed list of actions, and links only on six sites. If anything falls outside the list, nothing runs. Otherwise the Pi runs the steps, then checks for itself that playback started: an audio stream from the browser three times in a row, or Kodi reporting that the video is moving. If the check fails, the phone shows the stage where it stopped.</desc><defs><marker id="tva" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="tvm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="10" y="10" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145.0" y="32" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Request from the phone</text><text x="145.0" y="50" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">typed or spoken</text><path d="M145.0 62 L145.0 84" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="10" y="86" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145.0" y="108" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Language model</text><text x="145.0" y="126" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">writes a short plan, nothing else</text><path d="M145.0 138 L145.0 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="10" y="162" width="270" height="68" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="145.0" y="183" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Plan check</text><text x="145.0" y="201" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">up to 12 steps</text><text x="145.0" y="218" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">closed action list · 6 sites</text><path d="M145.0 230 L145.0 252" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="310" y="169" width="120" height="54" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="370.0" y="192" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">Outside the list</text><text x="370.0" y="210" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">nothing runs</text><path d="M280 196 L308 196" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#tvm)"/><rect x="10" y="254" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145.0" y="276" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">The Pi runs the steps</text><text x="145.0" y="294" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">opens the app, searches, plays</text><path d="M145.0 306 L145.0 328" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="10" y="330" width="270" height="68" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="145.0" y="351" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Playback check</text><text x="145.0" y="369" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">browser audio, 3 times in a row</text><text x="145.0" y="386" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">or Kodi: is the video moving?</text><path d="M145.0 398 L145.0 420" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="310" y="330" width="120" height="68" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="370.0" y="351" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">Check fails</text><text x="370.0" y="369" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">phone shows</text><text x="370.0" y="386" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">where it stopped</text><path d="M280 364 L308 364" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#tvm)"/><rect x="45.0" y="422" width="200" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="145.0" y="447" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Playing on the TV</text></svg><figcaption>The model only proposes. Code checks the plan before anything runs; the Pi checks the result.</figcaption></figure>

## The parts nobody notices

Some of it took real work, and the point is that no one at home sees it. If the TV loses the sound, it comes back on its own. Video that used to stutter plays smoothly. Updates and restarts wait until nothing is playing, so nobody is cut off in the middle of an episode.

The stutter shows how I chase these. On the first evening with the new player I noticed a small hitch every few seconds, and asked to fix it right away, mid-episode. The numbers ruled out the usual suspects: no dropped frames in decoding, nearly ten minutes buffered, a cool processor. The cause was arithmetic. The show ran at 23.976 frames a second and the TV at 60, which don't divide evenly. Now the Pi switches the TV's refresh rate to match each video. That fix made a new stutter: between episodes it flipped back and forth four times. So now it waits a minute before switching back, and never while an episode is loaded.

## How it's used now

It's the same TV. What changed is the evening: say the show, and it starts. Type in Hebrew, and it appears on the screen.

It's a project for one living room, not a product. That's what made it worth building: it fits how this house watches, not how a TV maker guessed we would.
