---
title: Turf 3D Scanner
teaser: A patented low-profile laser scanner that measures how tape and rubber crumb are distributed across an artificial turf field.
tags: Computer vision, Patent
meta: Collaborator | Zack Sutton
meta: Client | BioCore (NFL field research)
meta: Patent | US-20230096232-A1
link: Patent: Automated turf testing apparatus | https://patents.google.com/patent/US20230096232A1/en
link: Related: Surface Impact Tester | ../surface-impact-tester/
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Artificial turf is a balance of two things: the tape fibers and the rubber crumb infill around them. All tape makes the field too sticky. All crumb makes it too slippery. A good playing surface keeps the two in balance, and that balance drifts as the field wears and gets maintained.

We built an all-new computer vision system to measure it. The scanner finds the tape, uses color filtering to separate tape and crumb into different scan layers, and parses 3D scans from red and blue lasers to work out how the two are distributed across the surface: how much tape is showing above the crumb, how much crumb is available, and how evenly it's spread. That tells us the quality of the field and whether the maintenance strategy is working, and that feedback goes to the team that supports the stadium.

The interesting constraint: the whole thing had to be under three inches tall, ideally under two and a half, because it mounts to the bottom of a machine that sits down on the field to collect other measurements. So the lasers are steered with flying optics, first-surface mirrors on precisely controlled planetary-geared stepper motors, and the stepper position is correlated with what the calibrated camera sees. That lets us scan and calibrate the depth of the surface very precisely. We used 3D printed calibration targets to calibrate the measurement of the volume from each of the 8 lasers (4 red, 4 blue).

Built for BioCore, the engineering research group behind the NFL's field-surface testing. It is now part of the patent of the larger measurement system.
