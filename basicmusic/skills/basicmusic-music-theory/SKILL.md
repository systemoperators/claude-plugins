---
name: basicmusic-music-theory
description: "Music theory in plain words with the Basic Music tools: keys, scales and modes, why chords fit, transposing, capo math, roman numerals and Nashville numbers, with get_scale and explain_chords. Use when someone asks \"what key is this song in\", \"what scale goes with these chords\", \"why do these chords work\", \"transpose to G\", \"what capo to play in A\", \"roman numerals\", \"Nashville number system\", or \"relative minor\"."
---

# Music theory with Basic Music

Use this for questions about keys, scales and why chords fit. People ask:

- "what key is this song in"
- "what scale goes with these chords"
- "why do these chords sound good together"
- "transpose this to G"
- "what capo do I need to play in A"
- "roman numerals for these chords"
- "Nashville numbers"
- "relative minor of C"

## Which tool

- The notes of a key or a scale (major, minor, the modes, pentatonic, blues): get_scale.
- A song's chords: explain_chords with the chords in order says the key, each chord's roman numeral, and why it fits there.
- A song in another key: transpose_chords with their chart and the key or the semitones; on guitar it also says the capo that keeps the shapes.
- A capo to play in a key with easier shapes: find_easiest_chords with the chords and their instrument.

## A song they name

- Pass the song's name as song and the artist as artist where a tool takes them (get_chord_shapes, find_easiest_chords, get_strum_pattern), and use play_song to open the song with its sections, strum and tempo.
- Use the chords the person gives. When they give none and you know the common chords of the song, use those and say so; they can paste theirs.
- Give chords and never lyrics.

## Plain answers

- Roman numerals count the chords of a key from its root: in C, C is I, Dm ii, Em iii, F IV, G V, Am vi, Bdim vii°. Upper case is major, lower case minor.
- Nashville numbers write the same with plain numbers, 1 4 5 6m, so a band can play the chart in any key: in G, 1 4 5 6m is G C D Em.
- A capo on fret n raises the sound by n half steps: G shapes with a capo on 2 sound in A.
- Relative keys share their notes: A minor and C major, E minor and G major. The relative minor's root is the sixth note of the major scale.
- Chords fit a key when their notes are in its scale; a chord from outside (a borrowed chord, like Fm in C) adds color and explain_chords names it.

## Keep it practical

- One idea at a time, with the chords from their song as the example.
