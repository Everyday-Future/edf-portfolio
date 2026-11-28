---
title: MBooth GenIQ
teaser: Measuring how LLMs describe and recommend a brand, across combinations of contexts based on personas and common questions.
tags: Generative AI, Research
meta: Client | MBooth
meta: Method | Combinatoric querying of generative models
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
GenIQ is a system developed for MBooth to look at how generative AI describes brands to users. What kinds of questions can people ask an AI, which brands will it recommend, and what qualifying information will it give? In particular, will it spread disinformation about products that it picked up from forums? And will it recommend different products to different demographics, or for different problems?

Our strategy was combinatoric querying: running different generative models across different demographic information and use cases, built from keyword research for the brand. By priming the models with different information, different customer approaches and different ways of asking, we could essentially warp the latent space of the LLM and understand how it evaluates the brand.

The result is a set of templated formats for querying generative models and learning how brands are being explained to users.
