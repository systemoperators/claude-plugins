---
name: basicmusic-what-chord-is-this
description: "A chord named from its shape with the Basic Music tools and find_chord_name: frets or tab (\"x32010\"), fingers described in words, or notes, on guitar, ukulele, bass, mandolin or banjo. Use when someone asks \"what chord is x32010\", \"what chord am I playing\", \"name this chord\", \"what is 0003 on ukulele\", \"chord finder\", or \"what chord is C E G\"."
---

# What chord is this, with Basic Music

Use this when someone has a shape and wants its name. People ask:

- "what chord is x32010"
- "what chord am I playing"
- "name this chord"
- "what is 0003 on ukulele"
- "my fingers are on the 2nd fret of the A and D strings"
- "what chord is C E G"

## From frets

- find_chord_name with frets, one per string from the lowest string to the highest: x for a string not played, 0 for open ("x32010", "x 3 2 0 1 0", "3-2-0-0-0-3"). instrument is guitar, ukulele, bass, mandolin or banjo, and the tuning if it is not standard.
- It gives the names the shape goes by, best first (C, C/E), and the notes it sounds.

## From fingers in words

- Turn the words into frets first: the string, the fret and the finger, every other string open or not played. Say the frets you read ("so that is x02210") before you call find_chord_name, so they can correct a string.
- Strings are counted from the lowest, thickest one. When they number strings the other way (the thin E as string 1), say which way you read it.

## From notes or piano keys

- find_chord_name takes frets only. Name the chord from the notes, then call get_chord_shapes with that name and check its notes are the ones they gave.

## Then

- Easier ways to play it: get_chord_shapes with easy.
- Why it fits in their song: explain_chords with the song's chords.
- A song they name: pass the song's name as song and the artist as artist to get_chord_shapes and find_easiest_chords. Give chords and never lyrics.
