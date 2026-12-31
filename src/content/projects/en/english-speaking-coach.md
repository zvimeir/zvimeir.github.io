---
slug: "english-speaking-coach"
title: "English Coach"
summary: "A local system that teaches dyslexic learners to read English without assembling letters: hear it first, read a short chunk, get one note at a time."
pitch: "How do you get a brain to learn what it isn't built to learn? Give it another way in."
role: "[Placeholder]"
stack: [{"name":"Python","why":"Local server, chunking, weakness profile and spaced review"},{"name":"Faster-Whisper","why":"Local speech recognition: what you actually read"},{"name":"Pronunciada + ZIPA","why":"Phone-level pronunciation scoring"},{"name":"Claude Code (headless)","why":"Hebrew coaching text, conversation and new passages, with tools disabled"},{"name":"Windows speech / Kokoro","why":"Reference audio at normal and slow speed"},{"name":"HTML/CSS/JavaScript","why":"Hebrew browser UI, also usable from a phone"}]
variant: "tool"
domain: ["education","ai-tools"]
tech: ["python","whisper","claude","javascript"]
status: "open-source"
year: null
cover: {"src":"/english-speaking-coach/hero.webp","alt":"The i in ship and the ee in sheep are highlighted above stylized sound waves and the symbols /ɪ/ and /i/.","fit":"cover"}
hero: {"type":"image","src":"/english-speaking-coach/hero.webp","alt":"The i in ship and the ee in sheep are highlighted above stylized sound waves and the symbols /ɪ/ and /i/.","fit":"cover","caption":"The listening drill pairs ship and sheep to practise hearing the difference between their vowels."}
links: {"code":"https://github.com/zvimeir/english-speaking-coach","readme":"https://github.com/zvimeir/english-speaking-coach#readme"}
featured: false
order: 3
longform: true
availability: repo
license: MIT
card: {"short": "For dyslexic readers, sounding out letters never becomes automatic. I built a local coach that goes around it: hear first, short chunks, one note at a time."}
---

<p class="hook">How do you get a brain to learn what it isn't built to learn?</p>

English Coach is a system that teaches dyslexic learners to read English. It does not try to make them better at decoding letter by letter. It gives the brain other ways to reach a word: hear it before reading it, meet it inside a short chunk, slow down when needed, and get one correction at a time.

## The problem: the letters don't tell you how a word sounds

English spelling does not predict sound. The same letters, ough, sound different in *though*, *through* and *tough*. A reader who builds words by turning letters into sounds has to know in advance when the rule does not apply, and that happens in almost every line.

For dyslexic readers, that letter-to-sound assembly never becomes automatic. Each word is worked out again from scratch, and reading stays slow and tiring even after years. That is why "just read more" fails: it rehearses, over and over, the exact pathway that never formed.

I built the system because I know the problem from the inside.

## The principle: go around it, not through it

Instead of pushing harder on what does not work, the system opens other routes to the word:

- **Hear it first, then read it.** By default, each chunk is read aloud as you reach it. When your eye meets a word, its sound is already in your head.
- **Whole words, short chunks.** Text is split into short chunks, and reading is checked at the level of words, not letters.
- **A slower pace.** Any chunk can be played slowly, at 75% speed. In listen-and-repeat drills the slow version plays first, then the normal one.
- **One piece of feedback at a time.** After each attempt you get a single note in Hebrew: one word to read again, or one mouth tip for one sound.

<div class="beat stacked">
<p>On screen, the chunk you are reading sits between two &amp; marks. Listen, Slow and Record are right below it.</p>
<figure class="shot"><img src="/english-speaking-coach/reading.webp" alt="The reading screen: a passage titled The clever octopus with the first sentence highlighted between two ampersands, and buttons for Next, My voice, Record, Slow, Listen and Previous" width="820" height="780" loading="lazy" /><figcaption>The reading screen. The interface is in Hebrew.</figcaption></figure>
</div>

## How the system does it

Everything runs on the learner's own computer, with a Hebrew interface in the browser. Each chunk goes through five stages:

1. **Reference audio.** The chunk is synthesised ahead of time, first at normal speed and then slow, with installed Windows English voices or an optional local Kokoro model. The audio is ready before you need it.
2. **Chunking.** A chunk ends at the end of a sentence. Long sentences split at natural breaks, and one- or two-word sentences join a neighbour, so no chunk is a stray fragment.
3. **Speech recognition.** The learner records their reading, and Faster-Whisper transcribes it locally with word timings (large-v3 on an NVIDIA GPU, or a smaller model on the CPU). A comparison with the chunk separates three different problems: a skipped word, an added word, and a word read as a different word.

<div class="beat stacked">
<p>In this demo reading, <em>arms</em> was read as <em>legs</em> and <em>three</em> was skipped. The system caught both, and the note on top deals with one word only.</p>
<figure class="shot"><img src="/english-speaking-coach/feedback.webp" alt="Feedback after a reading: arms and three underlined in the sentence, a score of 77, one Hebrew tip on the r sound in arms, and a list showing arms heard as legs and three skipped, with expected and heard phones" width="820" height="925" loading="lazy" /><figcaption>Feedback on a demo recording made with a synthetic voice. This is the built-in feedback, without Claude.</figcaption></figure>
</div>

4. **Pronunciation scoring.** Pronunciada with the ZIPA model scores each word and each phone. A second pass aligns the phones heard with the expected ones (Needleman-Wunsch, with costs from articulatory features) and runs targeted checks for errors typical of Hebrew speakers, such as *th* said as *t* or *s*, *w* said as *v*, and dropped endings. When a sound cannot be judged with confidence, the system says "worth checking" and suggests comparing the recording with the reference instead of declaring you wrong.
5. **Choosing the next exercise.** If a word was misread, that word is the target. Otherwise it is the word with the lowest score, and the weakest sound inside it. You retry it in a short sentence, and it joins a review queue that comes back after 1, 3, 7 and 14 days; forgetting it starts the cycle again.

<div class="beat stacked">
<p>The weakness profile is recomputed from every attempt. A sound moves from <em>learning</em> to <em>maintenance</em> after two clean sessions in a row, to <em>done</em> after five, and back to <em>learning</em> if the problem returns.</p>
<figure class="shot"><img src="/english-speaking-coach/weakness.webp" alt="The What to strengthen report: sounds to practise, each with how many times it was missed, examples such as arms, three and hearts, a learning status tag, a Hebrew mouth tip, and a list of words missed more than once" width="820" height="880" loading="lazy" /><figcaption>The weakness profile after a few demo attempts</figcaption></figure>
</div>
<div class="beat stacked">
<p>The profile also picks minimal pairs for listening drills, such as <em>ship</em> and <em>sheep</em> or <em>think</em> and <em>sink</em>. You hear one word and choose which one it was.</p>
<figure class="shot"><img src="/english-speaking-coach/listening.webp" alt="The What did you hear drill: word 1 of 5, a Play button and two choices, think and sink" width="820" height="195" loading="lazy" /><figcaption>A listening drill on think and sink</figcaption></figure>
</div>

The written feedback comes from Claude, run through Claude Code in headless mode. It receives only text (the chunk, the transcript and the scores) and never hears the audio. It is told to stay within 30 words, never to invent errors that are not in the data, and to start with the word to read again. Without Claude, the system keeps working with built-in feedback messages, the weakness report, focused retries and listening drills.

## What building it taught me

**A learning system has to know what it doesn't know.** Some sounds, such as *th* and *w*, are inherently hard to detect. Confident wrong feedback teaches a mistake, so the system labels an estimate as an estimate.

**Progress needs evidence.** A sound is not marked as a problem after one slip, or as solved after one success. Only a run of clean sessions moves it.

**Trust is part of the product.** Your voice stays on your computer, and recordings are deleted when the app closes. Claude runs with tools, plugins and MCP servers disabled, and the system rejects any session that loaded them. Models are pinned to exact versions: the downloader checks the size and SHA256 of all 3.65 GB of model files, and Python packages are installed with hashes.

**The open question** is which of these pathways shortens the road more than the others. Every attempt is already logged, so the data to answer it is being collected.

Model-free unit tests run on Windows in GitHub Actions.

<aside class="cta-box">
<p><strong>English Coach is open source under the MIT license.</strong> Install it on Windows, download the models and start reading.</p>
<a class="btn btn-primary" href="https://github.com/zvimeir/english-speaking-coach">View the code on GitHub ↗</a>
</aside>
