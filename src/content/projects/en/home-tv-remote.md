---
slug: "home-tv-remote"
title: "The Home TV and the Phone Remote"
summary: "An old smart TV, a family that mostly watches episodes, and a remote that made getting to the episode the hard part. So I made my phone the remote."
pitch: "The TV was fine. Getting to the episode wasn't. Now I just ask for it."
role: "[Placeholder]"
stack: [{"name":"Raspberry Pi 4","why":"A small box behind the TV"},{"name":"Phone web app","why":"The remote"}]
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

It has the usual buttons, but what matters is what a normal remote can't do. I type in Hebrew or English straight into whatever is open on the TV. The screen works as a touchpad for websites that were never meant for a remote. And a row at the bottom opens my own pages, like my book list or a bird identifier, full screen with one tap.

## Just ask for it

The part I use most is a tab where I simply ask. I type or say "open YouTube and search for country music", or a show with a season and an episode. It opens the right app, goes there, and checks that it actually started playing.

It also knows what's on screen. Early on I asked "does this series have a dubbed second season?" and it answered that it didn't know what I was watching. Now it sees what's playing and answers about that.

## The parts nobody notices

Some of it took real work, and the point is that no one at home sees it. If the TV loses the sound, it comes back on its own. Video that used to stutter plays smoothly. Updates and restarts wait until nothing is playing, so nobody is cut off in the middle of an episode.

## How it's used now

It's the same TV. What changed is the evening: say the show, and it starts. Type in Hebrew, and it appears on the screen.

It's a project for one living room, not a product. That's what made it worth building: it fits how this house watches, not how a TV maker guessed we would.

*Under the hood, in one line: a Raspberry Pi behind the TV, and a language model that can only pick from a fixed list of remote actions.*
