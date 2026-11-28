---
title: Eye-Tracking In Radiology
teaser: An open-source infrared eye tracking study that shows how novice and expert surgeons scan across bunion radiographs to diagnose severity.
tags: Computer vision, Research
meta: Collaborator | Nick Giovinco
meta: Partner | Emory University Podiatric Surgery Department
meta: Software | OGAMA (open source)  
link: the paper | https://www.jfas.org/article/S1067-2516(14)00419-0/abstract
link: OGAMA eye-tracking software | https://github.com/avosskuehler/ogama
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
A collaboration with surgeons at Emory University. We built an eye tracker from a camera with its infrared filter pulled off, infrared LEDs to light up the viewer's pupils, and the open-source eye-tracking software OGAMA. After a calibration routine, the system learns where on the screen you're looking.

Once it was calibrated, novice and expert surgeons looked at bunion radiographs and graded each patient's severity while we recorded their saccades, the patterns their eyes made moving across the image.

We expected experts to use more of their peripheral vision, the same way professional soccer players don't stare at the ball but take in the context around it. Experts use a wide cone of vision to take in more information instead of focusing on individual items. And that's what we found: the novices did more deliberate seeking across the joints and the different points of interest, while the experts settled on one area for a long time, took in all the information, and made a confident assessment. The experts' grades also agreed with each other much more tightly than the novices' did.
