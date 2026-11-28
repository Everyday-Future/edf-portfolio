---
title: Mayo Clinic Patient Scheduling
teaser: Improve patient outcomes with semi-automated scheduling using a custom algorithm ensemble that allows department-specific optimization.
tags: Machine learning, Healthcare
meta: Client | Mayo Clinic
meta: Status | Still in use
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Mayo Clinic was developing a digital front door: a lightweight, efficient mobile app and scheduling system as the front door to Mayo Clinic and its network of resources. Mayo sees some of the sickest patients in the world, and it's important that they get care as quickly and efficiently as possible.

My part of the effort was to design an algorithm to look at patients' symptoms and automatically schedule as many patients as we accurately could. To solve it, I built an ensemble of classifiers training on a k-folded dataset. If the classifiers agree with each other, that consensus points to the best scheduling choice. If they disagree, that's a sign of a guess, and a human should get involved.

That gave us a confidence measure, and it lets leadership choose the share of cases that get scheduled automatically versus deferred to a person, based on risk: what percentage of calls do they want handled, and at what error rate. The curve moves as we gather more data and learn more about patients, so the same setting yields better results over time. Therefore, the system is designed to become more confident as it learns, with a measure of confidence that's reliable and scientific. It's still in use today.

I architected it in kubernetes with the "rendezvous architecture" using a flask api to add tasks to a task queue. Workers running the ensemble pull inference tasks from the queue and add the response to a designated out queue. The API waits for the answer in that queue and then returns it to the user. This allows the API and Inference architectures to decouple and scale separately and also gives grace periods to make deployment more resilient. 
