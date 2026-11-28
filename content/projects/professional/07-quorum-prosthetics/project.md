---
title: Quorum Prosthetics prototype
teaser: Designing a custom prosthetic based on a 3D scan. A novel Blender plugin that routes tension cables and places dials around an actual 3D scan of a user's limb.
tags: 3D modeling, Medical devices
meta: Collaborator | Taylor Slade, DevOpsGo LLC
meta: Client | Quorum Prosthetics
meta: Tools | Custom Blender plugin
meta: Status | Shelved
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Quorum Prosthetics makes adjustable prosthetic sockets with a tensioning dial, the same kind of knob you'd find on a ski boot, that tightens or releases the fit. That matters because people's blood flow changes throughout the day, so the right fit and comfort for a prosthetic isn't a single fixed value. It needs to be adjustable.

To do that, each socket has to be custom designed and 3D printed, and Quorum wanted to look at semi-automating the process. Could we take the surface scan of the limb and use surface normals and routing algorithms to route the cable through the 3D print and place the connection points for the control dials and padding? And could it be customizable enough that designers could move the pads to the best comfort location for the user and have everything automatically re-routed from there?

We built it as a custom Blender plugin with its own menus and a multi-step process that builds the system around the 3D scan of the user's limb. The presentation and demo were well received, but iterating it into a manufacturable, 3D-printable product needed grant funding that wasn't available at the time, and the project is shelved indefinitely. Unfortunately, this one didn't make it into production.
