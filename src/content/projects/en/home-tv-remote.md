---
slug: "home-tv-remote"
title: "The Home TV and the Phone Remote"
summary: "A Raspberry Pi behind an old smart TV, a phone remote you can talk to, and a build tab that changes it from the couch, with one-tap undo."
pitch: "I wanted to change my TV remote from the couch. So the remote learned to rebuild itself, with an undo button."
role: "[Placeholder]"
stack: [{"name":"Raspberry Pi 4","why":"The TV box: apps, players and the remote's server, next to jobs that must keep running"},{"name":"Kodi","why":"The home screen and the player that uses the Pi's hardware video decoder"},{"name":"Android in a container","why":"The official broadcaster apps, run on demand and switched off at night"},{"name":"Python","why":"The remote's server, the self-healing services and the checks before every change"},{"name":"HTML/CSS/JavaScript","why":"The phone remote, an installable web app"},{"name":"Codex","why":"The model behind the remote's agent and build tab, and much of the build"}]
variant: "tool"
domain: ["hardware","ai-tools"]
tech: ["python","javascript"]
status: "live"
year: null
cover: {"src":"/home-tv-remote/hero.webp","alt":"Illustration: a phone acting as a remote sends requests to a Raspberry Pi, which sends picture and sound to the TV over one HDMI cable and fixes itself when the sound drops.","fit":"cover"}
hero: {"type":"image","src":"/home-tv-remote/hero.webp","alt":"Illustration: a phone acting as a remote sends requests to a Raspberry Pi, which sends picture and sound to the TV over one HDMI cable and fixes itself when the sound drops.","fit":"cover","caption":"Ask from the phone, see it on the TV, undo it in one tap."}
links: {}
metrics: [{"value":"35% → 0","label":"dropped frames, H.264 in the native player"},{"value":"2.4×","label":"faster HEVC decoding in hardware, at under a third of the CPU"},{"value":"183","label":"tests before the build tab went live"}]
featured: false
order: 8
longform: true
---

<p class="hook">The TV in our living room is a "smart" TV from another decade: Android 4.4, 512 MB of memory, and apps that no longer update.</p>

I didn't replace the TV. I replaced what's inside it. A Raspberry Pi 4 with 8 GB of memory now sits behind it on one HDMI cable and a wired network connection, and my phone is the remote.

It's a project for one living room, not a product. But it became a good lesson in what "it works" means at home: the picture doesn't stutter, the sound comes back on its own, and nothing I change from the couch can leave the TV broken.

## What we actually watch

Before building anything I wrote down what the house watches. The three main Israeli channels, Kan 11, 12 and 13, mostly as episodes that already aired. Live TV is rare, mainly finals and competitions. Then YouTube, a streaming app, and a browser.

I prefer the official apps over websites, so the Pi runs Android in a container for them. Kodi is the home screen and the main player. The browser stays as a fallback.

There was one hard constraint. The same Pi already runs other always-on jobs, including a nightly batch that peaks at about 1.5 GB of memory. The TV is allowed to be the least important thing on the box. It gets a capped share of the processor and memory, and Android is blocked overnight, from 23:20 to 04:05, while the batch runs.

## The phone is the remote

The remote is a web app installed on my phone. It has the buttons you'd expect: arrows, OK, back, volume and power. It also has a row of my own apps, so the TV can open the dashboards I already use on my computer.

It also has an agent tab. I can type "play the next episode" or "open YouTube and search for…", and a model turns the request into a short list of actions. The model has no tools. It can't run commands, browse or touch files. It can only return actions from a closed list, like launch, key, volume or play, and the server checks every action before it runs.

Early on the agent failed in an instructive way. I asked whether the series I was watching had a dubbed second season, and it answered that it had no idea what I was watching. Then I said "it's open right now", and it said again that it had no way to know. It was right: it got only my words, with no context and no memory of the previous message.

The fix keeps the model tool-free. Before each request, the server collects the facts itself: what's playing, which episode, which audio and subtitle tracks the file has. It hands them to the model as data. If a fact is missing, the model can ask for one lookup from a fixed list, and the server runs it. It's built to say "probably" when the only evidence is a label in a listing, and "yes" only when the file is open and the track is right there.

## The build tab: change it from the couch

The part I enjoy most is the build tab. I write "make the volume buttons bigger" or "move YouTube to the top of the home screen", and the change happens right away. If I don't like it, one tap undoes it.

<div class="beat stacked">
<p>Behind that one tap, every request goes through the same path.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 470" role="img" aria-labelledby="htvet htved" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit"><title id="htvet">How a change requested from the phone reaches the TV</title><desc id="htved">I type a request in the phone remote. On the Pi, a model with no tools proposes edits. A separate checker re-validates them and refuses any change to what a button does. The remote changes at once. A change to the TV home screen waits until nothing is playing. Every change is saved as a version, so one tap undoes it.</desc><defs><marker id="htva" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="htvm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="90" y="10" width="260" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Phone: the build tab</text><text x="220" y="53" text-anchor="middle" font-size="12.5" fill="#9aa3ae">"make the volume buttons bigger"</text><path d="M220 68 L220 96" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><rect x="40" y="98" width="360" height="190" rx="12" fill="none" stroke="#2f3a40" stroke-width="1.5" stroke-dasharray="5 5"/><text x="56" y="118" font-size="12" fill="#9aa3ae">on the Raspberry Pi</text><rect x="70" y="128" width="300" height="52" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="150" text-anchor="middle" font-size="14.5" font-weight="600" fill="#e8eaed">Model proposes edits</text><text x="220" y="167" text-anchor="middle" font-size="12.5" fill="#9fd9c6">no tools · returns edits only</text><path d="M220 180 L220 204" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><rect x="70" y="206" width="300" height="66" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="228" text-anchor="middle" font-size="14.5" font-weight="600" fill="#e8eaed">Separate checker</text><text x="220" y="245" text-anchor="middle" font-size="12.5" fill="#9fd9c6">syntax and tests · saved as a version</text><text x="220" y="261" text-anchor="middle" font-size="12.5" fill="#9fd9c6">refuses changes to what a button does</text><path d="M160 272 L105 322" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><path d="M280 272 L335 322" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#htva)"/><rect x="10" y="324" width="190" height="62" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="350" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">Remote</text><text x="105" y="368" text-anchor="middle" font-size="12.5" fill="#9aa3ae">changes at once</text><rect x="240" y="324" width="190" height="62" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="350" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">TV home screen</text><text x="335" y="368" text-anchor="middle" font-size="12.5" fill="#9aa3ae">waits until nothing plays</text><path d="M105 386 L170 418" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#htvm)"/><path d="M335 386 L270 418" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#htvm)"/><rect x="110" y="420" width="220" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="445" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">Undo: one tap</text></svg><figcaption>The model suggests. A separate checker decides. Every change can be undone.</figcaption></figure>
</div>

A remote that rewrites its own code is a new kind of permission, so I set the boundaries before anything was built. The model still has no tools. It returns proposed edits, and a separate component checks them again: the code must parse, the tests must pass, and every change is saved as a version with a line in a build log.

The remote changes immediately. The TV's home screen can change too, but only its look. If an edit tries to change what a button does, it's refused. And a TV change is applied only when nothing is playing. If someone is watching, it waits and applies itself when the show ends.

Undo goes back one version. There's also a bare emergency undo page that doesn't depend on the remote's own code, because the one change you most need to undo is the one that broke the remote. Before it went live, 183 tests passed on my computer and on the Pi.

## Making the picture stop stuttering

The first real problem was the streaming app. Inside Android it had no access to the Pi's video decoder, so it decoded in software. HEVC 10-bit video, a common format today, stuttered or froze. Kodi, running natively, played the same kind of file smoothly.

I checked two options before touching anything. Giving Android the hardware decoder looked expensive: the Android image had only software codecs, and I found no existing project that did it on the Pi. Running the app natively on Linux looked cheaper. A quick test with a native player showed hardware decoding at least 2.4 times faster than software, using less than a third of the processor, even while the box was busy.

So the app now runs natively, and tuning its player did the rest. For H.264, dropped frames went from 35% to zero and processor use from 78% to 42%. For HEVC 10-bit, a zero-copy profile cut dropped frames from about 10% to about 3%, and processor use from 143% to 92% (100% is one core). Kodi stays the fallback for the hardest files. A small service also matches the TV's refresh rate to the film's frame rate, and in a live check at 23.976 frames per second it dropped no frames.

## Sound that comes back by itself

The bug I liked least was silent. Every so often, the Pi's audio system lost the TV as a sound output, when two components grabbed the HDMI audio device at the same moment. The picture played and the sound was simply gone.

Now a small service checks every 10 seconds. If the TV is connected but the sound output has been missing twice in a row, it resets the audio device. In a live test, the sound came back about 14 seconds after I switched the output off.

That uncovered a second layer. Kodi's audio engine sometimes stayed stuck even after the output came back. So after every fix, the service plays a moment of silence through Kodi. If that fails, it restarts the TV launcher, but only when nothing is playing and Android isn't running. There's no alert and nobody needs to know. The TV just has sound.

## What building it taught me

**Home use is about recovery.** The house doesn't care how clever the system is. It cares that the sound comes back.

**Give a model context, not tools.** The remote's agent can answer better without getting any new power. The server collects the facts, and the model only reasons about them.

**Undo is what makes instant possible.** I let changes apply immediately because a version history and an emergency undo page sit behind every one of them.

**Measure before you choose.** One small test settled hardware decoding versus software before any rebuild started.

**Never interrupt the viewer.** Installs, restarts and TV changes wait until nothing is playing.

A few things are still open. Automatic episode navigation in two of the broadcaster apps hasn't been fully tested, and HDR hasn't been checked at all.
