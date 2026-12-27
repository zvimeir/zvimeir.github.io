---
slug: "home-tv-remote"
title: "The Home TV and the Phone Remote"
summary: "A Raspberry Pi behind an old smart TV, and a phone remote built around how our house watches: shortcuts to my own pages, and an agent tab I use all the time."
pitch: "I didn't want a new TV. I wanted a remote built around how we actually watch, so I made my phone into one."
role: "[Placeholder]"
stack: [{"name":"Raspberry Pi 4","why":"The TV box: apps, players and the remote's server, next to jobs that must keep running"},{"name":"Kodi","why":"The home screen and the player that uses the Pi's hardware video decoder"},{"name":"Android in a container","why":"The official broadcaster apps, run on demand and switched off at night"},{"name":"Python","why":"The remote's server, the agent's checks and the services that keep the TV working"},{"name":"HTML/CSS/JavaScript","why":"The phone remote, an installable web app"},{"name":"Codex","why":"The model behind the remote's agent and build tab, and much of the build"}]
variant: "tool"
domain: ["hardware","ai-tools"]
tech: ["python","javascript"]
status: "live"
year: null
cover: {"src":"/home-tv-remote/hero.webp","alt":"Illustration: a phone acting as a remote sends requests to a Raspberry Pi, which sends picture and sound to the TV over one HDMI cable and fixes itself when the sound drops.","fit":"cover"}
hero: {"type":"image","src":"/home-tv-remote/hero.webp","alt":"Illustration: a phone acting as a remote sends requests to a Raspberry Pi, which sends picture and sound to the TV over one HDMI cable and fixes itself when the sound drops.","fit":"cover","caption":"Ask from the phone, see it on the TV."}
links: {}
metrics: [{"value":"6","label":"of my own pages, one tap away on the TV"},{"value":"12","label":"steps at most in an agent plan, all checked before any runs"},{"value":"35% → 0","label":"dropped frames, H.264 in the native player"}]
featured: false
order: 8
longform: true
---

<p class="hook">The TV in our living room is a "smart" TV from another decade: Android 4.4, 512 MB of memory, and apps that no longer update.</p>

I didn't replace the TV. I replaced what's inside it. A Raspberry Pi 4 with 8 GB of memory now sits behind it on one HDMI cable and a wired network connection, and my phone is the remote.

It's a project for one living room, not a product. What made it worth building is that every part fits how this house actually watches, not how a TV maker guessed we would.

## What we actually watch

Before building anything I wrote down what the house watches. The three main Israeli channels, Kan 11, 12 and 13, mostly as episodes that already aired. Live TV is rare, mainly finals and competitions. Then YouTube, a streaming app, and a browser.

I prefer the official apps over websites, so the Pi runs Android in a container for them. Kodi is the home screen and the main player. The browser stays as a fallback.

There was one hard constraint. The same Pi already runs other always-on jobs, including a nightly batch that peaks at about 1.5 GB of memory. The TV is allowed to be the least important thing on the box. It gets a capped share of the processor and memory, and Android is blocked overnight, from 23:20 to 04:05, while the batch runs.

## The phone is the remote

The remote is a web app installed on my phone's home screen. It's reachable only inside my private network, and it needs a one-time sign-in.

It has the buttons you'd expect: arrows, OK, back, play and pause, and a TV power button. Hold + or − and the volume keeps moving. There's also a slider and a mute button.

The screen doubles as a touchpad. Tap to click, tap with two fingers to right-click, scroll with two fingers, hold to drag. That matters on websites that were never built for a TV remote. And I can type in Hebrew or English straight into whatever field is open on the TV, which is the part a normal remote always made painful.

## Shortcuts to my own pages

At the bottom of the remote is a row of my own pages: my book list, a bird identifier, my job search, an English coach, a stock report and the hub of my agent system. One tap opens the page full screen on the TV. The home button closes it and returns to Kodi, and back goes one page back inside the site.

Some of those pages live on my computer. If it's off, the tile turns grey and says so, instead of opening a blank page. Adding a page means adding one line to a list on the Pi.

## The agent tab: the one I use a lot

The tab I actually use, and use a lot, is the agent. I type, or dictate, a request like "open YouTube and search for country music", "set the volume to 40", or a show, a season and an episode. The agent picks the right app, navigates to it, and checks that playback actually started. It reports what it did, and a stop button cancels the rest of a plan.

A model turns the request into a short plan, but the model has no tools. It can't run commands, browse or touch files. It returns actions from a closed list, like launch, key, volume or play, and the server checks the whole plan before any step runs. A plan can have up to 12 steps.

It became more useful once it could see what was on screen. At first it got only my words, so "does this series have a dubbed second season?" got "I don't know what you're watching." Now, before each request, the server itself collects the facts: what's playing, which episode, which audio and subtitle tracks. It hands them to the model as data, and the model still has no tools.

## The build tab: there when I need it

The remote also has a build tab. The idea is to change the remote itself in plain words, like "make the volume buttons bigger", with one tap to undo. I haven't used it yet. It's there for when I want it.

<div class="beat stacked">
<p>It's built so that no request can leave the TV broken.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 470" role="img" aria-labelledby="htvet htved" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit"><title id="htvet">How a change requested from the phone reaches the TV</title><desc id="htved">I type a request in the phone remote. On the Pi, a model with no tools proposes edits. A separate checker re-validates them and refuses any change to what a button does. The remote changes at once. A change to the TV home screen waits until nothing is playing. Every change is saved as a version, so one tap undoes it.</desc><defs><marker id="htva" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="htvm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="90" y="10" width="260" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Phone: the build tab</text><text x="220" y="53" text-anchor="middle" font-size="12.5" fill="#9aa3ae">"make the volume buttons bigger"</text><path d="M220 68 L220 96" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><rect x="40" y="98" width="360" height="190" rx="12" fill="none" stroke="#2f3a40" stroke-width="1.5" stroke-dasharray="5 5"/><text x="56" y="118" font-size="12" fill="#9aa3ae">on the Raspberry Pi</text><rect x="70" y="128" width="300" height="52" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="150" text-anchor="middle" font-size="14.5" font-weight="600" fill="#e8eaed">Model proposes edits</text><text x="220" y="167" text-anchor="middle" font-size="12.5" fill="#9fd9c6">no tools · returns edits only</text><path d="M220 180 L220 204" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><rect x="70" y="206" width="300" height="66" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="228" text-anchor="middle" font-size="14.5" font-weight="600" fill="#e8eaed">Separate checker</text><text x="220" y="245" text-anchor="middle" font-size="12.5" fill="#9fd9c6">syntax and tests · saved as a version</text><text x="220" y="261" text-anchor="middle" font-size="12.5" fill="#9fd9c6">refuses changes to what a button does</text><path d="M160 272 L105 322" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><path d="M280 272 L335 322" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><rect x="10" y="324" width="190" height="62" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="350" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Remote</text><text x="105" y="368" text-anchor="middle" font-size="12.5" fill="#9aa3ae">changes at once</text><rect x="240" y="324" width="190" height="62" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="350" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">TV home screen</text><text x="335" y="368" text-anchor="middle" font-size="12.5" fill="#9aa3ae">waits until nothing plays</text><path d="M105 386 L170 418" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#htvm)"/><path d="M335 386 L270 418" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#htvm)"/><rect x="110" y="420" width="220" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="445" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Undo: one tap</text></svg><figcaption>The model suggests. A separate checker decides. Every change can be undone.</figcaption></figure>
</div>

A remote that rewrites its own code is a new kind of permission, so I set the boundaries first. The model returns proposed edits, and a separate checker decides: the code must parse, the tests must pass, and every change is saved as a version. On the TV it may change only the look of the home screen, never what a button does, and only when nothing is playing. A bare emergency undo page works even if the remote itself breaks.

## Under the hood, briefly

Making it feel like a normal TV took some work underneath. The streaming app now runs natively on the Pi instead of inside Android, so it can use the hardware video decoder; for H.264, dropped frames went from 35% to zero. A small service matches the TV's refresh rate to the film's frame rate, and another brings the sound back on its own when the TV drops out as an audio output. Nobody in the house needs to know any of it.

## What building it taught me

**Build for the house, not for a spec sheet.** The value is in the fit: my own pages one tap away, typing in Hebrew, and asking for a show by name.

**Give a model context, not tools.** The agent answers better without getting any new power. The server collects the facts, and the model only reasons about them.

**Set boundaries before the feature.** The build tab's limits were decided before any code was written, so it can sit unused without being a risk.

**Never interrupt the viewer.** Installs, restarts and TV changes wait until nothing is playing.

A few things are still open. Automatic episode navigation in two of the broadcaster apps hasn't been fully tested, and HDR hasn't been checked at all.
