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
---

<p class="hook">The TV in our living room is a "smart" TV from another decade. The screen is fine. Its apps stopped updating long ago.</p>

The obvious fix was a new TV. But when I looked at what actually bothered us, it wasn't the screen. It was getting to what we wanted to watch.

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

## Just ask for it

The part I use most is a tab where I simply ask. I type or say "open YouTube and search for country music", or a show with a season and an episode. It opens the right app, goes there, and checks that it actually started playing.

It also knows what's on screen. Early on I asked "does this series have a dubbed second season?" and it answered that it didn't know what I was watching. Now it sees what's playing and answers about that.

## What the model is allowed to do

The language model only writes a short plan. The remote checks all of it before running a single step. A plan has at most 12 steps, and each step must come from a closed list: go home, press a key, set the volume, mute, turn the TV on or off, open an app from the installed list, search YouTube, open a link, play a show, or answer in words. Links open only on six sites: YouTube, Kan, Mako, 13tv, Stremio and Wikipedia. If anything in the plan falls outside that list, nothing runs.

Whether playback started is something the Pi checks for itself. On YouTube and Kan it looks for an active audio stream from the browser three times in a row, three seconds apart (an ad counts too). When an episode goes to Kodi, it asks Kodi whether that video is actually moving. If a check fails, the phone shows the stage where it stopped: search, season, episode or playback.

## The parts nobody notices

Some of it took real work, and the point is that no one at home sees it. If the TV loses the sound, it comes back on its own. Video that used to stutter plays smoothly. Updates and restarts wait until nothing is playing, so nobody is cut off in the middle of an episode.

## How it's used now

It's the same TV. What changed is the evening: say the show, and it starts. Type in Hebrew, and it appears on the screen.

It's a project for one living room, not a product. That's what made it worth building: it fits how this house watches, not how a TV maker guessed we would.
