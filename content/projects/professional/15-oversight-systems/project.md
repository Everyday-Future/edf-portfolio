---
title: Oversight Systems
teaser: Replacing per-client SQL and XML overlays with an in-memory Python engine: five hours down to four minutes.
tags: Software, Optimization
meta: Client | Oversight Systems
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Oversight Systems aggregated data for clients through a system of SQL queries and overlays. Each client had an isolated environment with its own SQL architecture, plus XML overlays to filter and query it. As users scaled, it became overcomplicated and multiplicatively inefficient, and they needed a more systematic approach.

I led the refactor to an in-memory Python transformation system that was as customizable as the SQL-and-overlay combination, but much more computationally efficient, with a faster turnaround. It took a five-hour process down to four minutes, and I expect that with a little more work we could have gotten it under 30 seconds. We were satisfied with that result and used what we learned to guide future projects.
