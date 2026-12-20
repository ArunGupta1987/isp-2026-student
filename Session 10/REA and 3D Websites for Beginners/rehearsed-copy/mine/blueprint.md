# Blueprint: ideas from a 3D portfolio website

- Site studied: Bruno Simon's 2019 portfolio (github.com/brunosimon/folio-2019)
- Licence: MIT (free to learn from and reuse, if the original copyright notice is kept with any copied code)
- Date: 20 December 2026

## What the site is
A tiny toy world you drive through with a small car. The "menu" is the world: you drive to a place to open a project.

## Ideas we learned, in our own words

1. **Two worlds that run side by side.** One hidden world does the physics (weight, bumps, wheels). A second world only draws. Every frame, the drawing copies the position and tilt of the physics body. Change one world without touching the other.
2. **Keys become simple on/off switches.** The keyboard only flips switches like "going forward" or "braking". The car reads the switches later. Touch screens can flip the same switches.
3. **A car is a box plus four spring-loaded wheels.** The physics car is an invisible box with four wheel positions. Its steering and engine push are just numbers set each frame. The pretty car model is separate.
4. **The camera follows lazily.** Each frame it moves a fixed small fraction (15%) of the remaining distance to the car. That gives smooth, slightly late following. The scroll wheel zooms with the same trick.
5. **Fake the light, do not simulate it.** The scene has no real lights. Each colour of object is painted with a picture of a lit ball (a "matcap"), so it looks shaded from every angle for almost no cost. A warm glow is mixed in near the floor.
6. **Fake shadows are flat dark pictures.** A soft dark patch sits just above the floor under each object. It fades as the object rises, and gets bigger or smaller with the object. No shadow calculation happens.

## Questions for our own version
- What is our "world", and what does the player drive or explore?
- Which two or three of these ideas do we actually need?
- What will we make differently so it is clearly ours?
