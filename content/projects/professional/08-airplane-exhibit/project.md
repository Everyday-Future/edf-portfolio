---
title: Airbus Airplane Exhibit
teaser: A model plane on a post that pitches, rolls and yaws with three joysticks, with the control surfaces on the plane matching the body movement.
tags: Mechatronics, Museum exhibit
meta: Collaborator | Eric Deren, Dzignlight Studios
meta: Client | Flight Works Alabama (Airbus)
meta: Controls | Pitch, roll and yaw
link: Flight Works Alabama | https://www.flightworksalabama.com/
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
Flight Works Alabama, the aerospace education center Airbus helped build next to its assembly line in Mobile, wanted an exhibit that shows how the control surfaces on an airplane work. The brief: an airplane on a post that responds to three joysticks on the display, one each for pitch, roll and yaw. The control surfaces on the model need to move the right way, and the plane needs to move the right way in three-dimensional space on the end of its post.

Pull back on the pitch stick and the elevators tilt up and the nose rises. Push the roll stick to one side and the ailerons move in opposite directions and the plane banks. The yaw stick swings the rudder, and the nose turns left or right.

We solved it with a push-rod and spring system balanced around a small connection plate on the plane, just two inches by two inches. Servos on the plane move its control surfaces, and stepper motors in the base move the plane, all tied into a central controller. The joystick inputs come in through an analog-to-digital converter, and the controller turns them into signals for how to move the base and the control surfaces so the plane ends up in the right position.
