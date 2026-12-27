---
name: outliner-drawings
description: "Draws in the person's Apple Notes through Outliner: a plan, a chart, a diagram, a map, a card or a sketch, as a real Notes drawing they can go on with by hand. Use when they ask to draw, sketch, chart or illustrate something in a note, or to change a drawing that is there."
---

# Drawings in Apple Notes

You write a small program, look at the picture it makes, fix it, and save it. It lands in the note as Apple's own drawing, so the person can draw on it with a finger or an Apple Pencil.

## The steps

1. Decide the one thing the drawing says. That is its title.
2. Start from the nearest example in references/examples.md and change it.
3. Put the block in the note's text, on lines of its own where the drawing goes, and call the note tool with dry_run:

   ````
   ```outliner-drawing style=sketch
   text('Trip to Porto', 24, 16, {size: 28});
   ```
   ````
4. Look at the picture in the answer, light and dark, and read its problems. Fix every one and look again. No problems listed is not enough: check that every word you wrote is there, nothing touches, and it says what they asked.
5. Save with the drawing's id from that answer, `![[drawing:drw_…]]`, on the same line of the note. What you saw is what is saved.

If the note tools do not mention drawings, Outliner on that Mac is too old to draw: say so, and offer the plan or the table as text.

## The paper

- 768 wide. The height follows what you draw. Keep 24 free at each side, and 16 at the top.
- On an iPhone the paper shows at about half size. Text is 16 or larger and titles are 28. Only small labels that repeat, like the days in a tracker, go down to 13.
- A line of text is taller than its size: 1.2 times in clean, 1.3 in ink, 1.4 in crayon, 1.6 in sketch and watercolor. Under a title of 28 at y 16, the next line starts at 56 in clean and at 66 in sketch.
- Five to nine things are enough. When there is more, make two drawings.

## Commands

- `rect(x, y, w, h, {fill, stroke, width, radius, text, size})`, `ellipse(x, y, w, h, o)`, `circle(cx, cy, r, o)`, `star(x, y, w, h, {points})`, `polygon(x, y, w, h, sides, o)`, `bubble(x, y, w, h, o)`
- `line(x1, y1, x2, y2, {stroke, width})`, `arrow(x1, y1, x2, y2, o)`
- `text(words, x, y, {size, bold, color, align, middle, width})`: x is the left edge, the center or the right edge, as align says. y is the top, or the middle with `middle: true`. `\n` starts a new line.
- `handwriting(words, x, y, {size, stroke, width, align})`: a title in script. x is its left edge, center or right edge, as align says. English letters and digits only, so use `text` for any other language.
- `doodle(name, x, y, {size, stroke, width})`: one of about 330 small line drawings (cat, teapot, sailboat, heart). The names are in references/doodles.md. It sits in the middle of a square: x and y are the square's top left corner, and size is its side.
- `path(d, {fill, stroke, x, y, scale})`: any SVG path. `pen(points, {stroke, width, pen})`: a line of your own.
- `svg(what, {x, y, width})`: an SVG, or a chart from Plot, D3 or rough. `d3` and `Plot` are there.
- `still(() => { … })`: what must look the same in dark mode, as one picture. It cannot be edited line by line.
- `image(data, x, y, w, h)`: a picture as a data: address, never a link.
- `canvas(w, h, {background})`: another size of paper.

## Styles

Clean is used when you name none. It suits plans, charts and diagrams, and its shapes can be moved one by one.

- `clean`: Apple's own shapes and letters.
- `sketch`: a pen drawn twice, for rooms, app screens and first ideas.
- `crayon`: colored in, for children, recipes and birthdays.
- `watercolor`: pale washes, for trips, gardens and cards. Keep its fills light.
- `ink`: a fountain pen, for family trees and books.

Pens for one shape: pen, pencil, marker, crayon, watercolor, fountainPen.

## What goes wrong

- Pen lines always lie over shapes, words and pictures, whatever you draw first. Start a stem under its flower, and stop a line before a word.
- Dark mode turns colors around: white becomes black, pale fills become deep ones, dark lines become light. Never name a color in the words ("the yellow box").
- Two or three colors that mean something are better than one for each thing. These read well both ways: blue #1F6FB2, green #2F7D4F, orange #C2571A, red #A83E52, yellow #E0A100, gray #4A4A4A. Their pale fills: #D6E8F7, #CFE6B8, #F8D6A2, #F3C4B4, #FFF1C2. Leave `fill` out for a shape that is empty: a white one turns black in dark mode.
- In a chart, say what it shows in the title ("3.1 kg less since October") and set `style: {fontSize: 16}`. Label the first and last value of a line, and every bar.
- Use their real names, dates and numbers from the note. Never invent one: ask, or leave the place empty to fill in by hand.
- `rect` with `text` is for one short line that fits the width. For two lines, draw the rect and then `text` with `\n`, `align: 'center'` and `middle: true`.
- Rooms that share a wall share its x or y exactly. When a plan has no measurements, write "Not to scale", and leave out doors and windows they did not mention.

## Changing a drawing

fetch_apple_item with the drawing's id gives its picture, the objects in it and the program when it was drawn here. Always fetch it first: a change to a drawing you have not looked at is refused, and so is one to a drawing the person drew in since.

Send a block with `edits=<id>` to update_apple_note_lines, for the drawing's own line in the note. Look at it with dry_run, then save its `![[drawing:drw_…]]` on the same line:

- `find({text: 'Friday'})`, `find({kind: 'stroke'})` or `find(o => o.y > 300)` gives objects. A text is found by any part of it, in any case. An object has `kind` (text, rect, ellipse, star, bubble, polygon, line, stroke, image), `text`, `x`, `y`, `w`, `h`, `fill`, `stroke`, `width` and `by`. The words in a box are a text of their own.
- `update(found, {x, y, w, h, text, fill, stroke, width})` changes them, and `remove(found)` takes them out. New commands add. `text` replaces all the words of the object, so write them whole.

"Make it $75", in a drawing with "Under $50" and "Above $50":

````
```outliner-drawing edits=9F0C5B1E-2D7A-4C2E-8E55-0A1B2C3D4E5F
update(find({text: 'Under $50'}), {text: 'Under $75'});
update(find({text: 'Above $50'}), {text: 'Above $75'});
```
````

What the person drew stays. Never remove or move a line of theirs (an object with no `by`) unless they asked. Every version is kept, so they can put an earlier one back.
