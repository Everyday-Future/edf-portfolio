---
title: Harmony Analytics refactor
teaser: Moving a data science system out of a tangle of Jupyter notebooks and into a lakehouse and automated pipeline on AWS.
tags: Software, Data engineering
meta: Client | Harmony Analytics
meta: Stack | AWS, data lakehouse
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Harmony Analytics ran their data science system on a complex structure of Jupyter notebooks. The homegrown analysis stack eventually outgrew its ability to support itself, and they needed some help refactoring.

I led the refactor into a better architecture: a data lakehouse and analysis stack running in AWS, with logs, error tracking and analytics exposed in a way that's much friendlier to continuous operations. We also significantly improved performance along the way, by cutting out data loading and data moving steps that had been implemented redundantly across the notebooks.
