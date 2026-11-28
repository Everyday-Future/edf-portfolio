---
title: Speech-to-Text App
teaser: Local-only dictation built on Whisper, for explaining complex ideas to language models at the speed of talking.
tags: Software, Open source
meta: Runs on | Windows, Linux, Mac
meta: Status | Open source
link: speech-interface on GitHub | https://github.com/Everyday-Future/speech-interface
link: OpenAI Whisper | https://github.com/openai/whisper
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
I needed a speech-to-text app to communicate with large language models at a high density: many, many words per minute, explaining very complex ideas or complex systems. So I built one that runs locally only. It uses OpenAI's Whisper models to transcribe your speech from your webcam's microphone, so you can just talk normally and get a dictation transcript on the fly.

I like it because it has two options: a faster model to get a result quickly, or an enhanced transcription for a more accurate result, and you pick whichever one you need. The transcripts land in editable fields, so you can make your point even better before you use it. It keeps a history of previous entries, so if you accidentally double click, you haven't erased anything. Recording works as press-and-hold or as a latching button.

It's open source, and it should work on Windows, Linux or Mac.
