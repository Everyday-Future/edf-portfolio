---
title: Post-Consumer Carpet Reclaim
teaser: Planning straight-line cuts through odd-shaped recycled carpet so an expensive skiving knife reclaims as much yarn as possible.
tags: Optimization, Recycling
meta: Client | Shaw Industries (pilot)
meta: Input | Post-consumer carpet up to 15 × 15 ft
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Post-consumer carpet (PCC) recycling is difficult for a lot of the same reasons other post-consumer recycling and reuse is difficult. Shaw Industries was piloting a two-part system for reclaiming yarn from the surface of old carpet, and I developed the cut planner for it.

Randomly shaped post-consumer carpet goes onto a robotic cut table that can move its knives to different widths, but can only cut straight across. The pieces are later fed into a skiving knife, essentially a horizontal bandsaw that cuts the yarn off the top of the carpet. That machine is expensive, and we pay for it by reclaiming yarn through it, so there's a real cost incentive to optimize how much carpet gets fed into the knife.

So we needed a cutting strategy for samples up to 15 by 15 feet, using only straight cuts, where the resulting pieces are easy to arrange on a conveyor table and make full use of the blade. I created an algorithm that takes any shape of post-consumer carpet and works out the optimal cuts to load the knife through the reclaim process.
