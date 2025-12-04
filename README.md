# OO programs with turtle graphics

A simple OO Python program make to create simple graphic

## Overview

This project is about making simple graphic using turtle graphics in python

## Project Structure
```
turtle_graphics/
│
├── README.md                          # This file
│
├── polygon_art.py
│
├── generate_preview/
│   ├── art1.jpg                      # Preview image on input 1
│   ├── art2.jpg                      # Preview image on input 2
│   ├── art3.jpg                      # Preview image on input 3
│   ├── art4.jpg                      # Preview image on input 4
│   ├── art5.jpg                      # Preview image on input 5
│   ├── art6.jpg                      # Preview image on input 6
│   ├── art7.jpg                      # Preview image on input 7
│   ├── art8.jpg                      # Preview image on input 8
│   ├── art9.jpg                      # Preview image on input 9
```

## Class Structure

### Shape
Initialize for other class shape attributes and method


 Attribute
- `num_sides`: number of polygon sides 
- `size`: size of polygon
- `orientation`: orientation of the drawing
- `location`: location x,y 
- `color`: RGB value of the color
- `boarder_size`: Size of Boarder
- `inside_repeat`: How many polygon to draw inside the original

### Method
 \+ is a public  
 \- is a private  
 \# is a protected 
#### + draw_polygon
Draw you a polygon using turtule module

#### + get_new_color
Return a tuple of random value of RGB

#### - set_property
map attribute names → fallback random values

#### + set_position
reposition the turtle and get a new location

#### + draw
Call set property and draw a polygon


### Painter
Manage user input and call Shape to draw
### Attribute
- `amount`: amount of the polygon we want to draw
- `side`: polygon sudes
- `randomized`: Setting to randoming property
- `inside_draw`: how many polygon we draw inside

#### + draw
draw a polygon base on input

#### + get_user_input
get user input