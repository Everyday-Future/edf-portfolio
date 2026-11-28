---
title: Deepdreaming Universes
teaser: Retraining DeepDream on landscapes and zooming into the places it hallucinates inside infinity cubes.
tags: Generative art, Neural networks
meta: Source images | Pocket Universes
meta: Training data | MIT Places
link: Google deepdream | https://github.com/google/deepdream
link: Related: Pocket Universes | ../pocket-universes/
# hero: 01.jpg          (optional — defaults to the first image by name)
# cover: 01.jpg         (optional — home-page card image; defaults to the hero)
# gallery: auto         (auto | grid | stack)
# caption: 02.jpg | Caption shown in the full-screen viewer
# focus: 01.jpg | top   (what stays visible when an image is cropped: top, bottom, left, right, or e.g. 50% 30%)
# draft: true           (hide this project)
---
About ten years ago, Google released DeepDream, which paints the hallucinations of a convolutional neural network onto an image to make it better fit the categories the model was trained on. It essentially hallucinates into images. The interesting thing is that what it hallucinates depends on the training set and the output targets of the classifier. Retrain the network and you change what it dreams into objects.

So that's what I did here. I took Pocket Universes pictures, used a network trained on the MIT Places image dataset to get landscapes, and built a progressive zoom and layering process to zoom into hallucinated places inside the infinity cubes.

The results were pretty interesting, but ultimately a little repetitive, so the project didn't develop much further. It was a really interesting look at early generative experiments, and I had a lot of fun with it.
