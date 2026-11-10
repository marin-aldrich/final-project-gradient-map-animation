# Gradient Map Animation

## Repository
https://github.com/marin-aldrich/final-project-gradient-map-animation.git

## Description
This program will take an image sequence, resize it, turn it into an animated clip, and use a gradient map that will shift in color over the duration of the clip. 

## Features
- Resize 
	- Use PIL to resize the images from a folder
- Gradient Map/Gradient editor
	- Make all the images grayscale and then map the pixels/assign new gradient colors, shift color values over duration of clip
- Animation 
	- Use moviepy to compile all the gradient images and turn them into a short animated clip 

## Challenges
- Need to research how create a gradient map
- Need to learn how to shift between gradient maps 
- Need to research how to optimize speed of program so that it does not take too long to render the gradient map on each individual frame

## Outcomes
Ideal Outcome:
- The ideal outcome would be a short animated clip that changes gradient map colors over the duration of the video. This for me would be interesting to apply to storyboards. 

Minimal Viable Outcome:
- The minimal viable outcome would be to apply a gradient map onto individal frames of an image sequence so that they have new color in the final animation clip 

## Milestones

- Week 1
  1. Implement resize
  2. Research and implement greyscale and how to create gradient mapping

- Week 2
  1. Implement gradient mapping
  2. Research and implement gradient shifting

- Week N (Final)
  1. Implement animation sequence
  2. Debug and make sure gradient mapping works correctly