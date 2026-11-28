---
title: Surface Impact Tester
teaser: Drops a fixed weight from a fixed height to measure how turf absorbs energy or sends it back into a football player's knees and ankles.
tags: Mechatronics, Lab Device
meta: Collaborator | Zack Sutton
meta: Client | BioCore (NFL field research)
meta: Measures | Impact deceleration and force distribution
link: Related: Turf 3D Scanner | ../turf-3d-scanner/
link: Related: Circuit Design | ../circuit-design/
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Another project for BioCore as part of NFL field research. The task was to build a system that drops a fixed weight from a fixed height and complies with the ASTM F1702 international measurement standard for how a surface rebounds.

We followed the specifications in the standard and used an airbag accelerometer to sense the deceleration of the falling mass, a servo motor to pull the latch that drops it, and a paired infrared LED and optical sensor to catch the position and speed of the piston at the moment of impact. With that data combined, we get a very clean, denoised and repeatable reading of the impact and how the force is distributed.

That force distribution correlates to what reflects back into a player's knee or ankle when they're cutting on that surface. So this is a playability measurement: how the field feels to the players, which ties directly to their safety and their performance. The custom circuit board inside is a further example of the [circuit design](../circuit-design/) work.
