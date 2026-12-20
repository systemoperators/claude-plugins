---
name: basicmusic-mandolin-and-banjo
description: "Mandolin and banjo chords, songs and tunings with the Basic Music tools: the easiest shapes through a whole song, a capo (with the banjo's fifth string), bluegrass chop timing, open G and double C banjo, and G D A E mandolin. Use when someone asks for \"mandolin chords\", \"banjo chords for Wagon Wheel\", \"how to play Man of Constant Sorrow on banjo\", \"bluegrass chords\", \"open G banjo\", or \"how to tune a mandolin\"."
---

# Mandolin and banjo with Basic Music

Use this for mandolin and banjo. People ask:

- "mandolin chords for Ripple"
- "banjo chords for Wagon Wheel"
- "how to play Man of Constant Sorrow on banjo"
- "easy mandolin chords"
- "open G banjo tuning"
- "bluegrass chords"
- "how do I tune a mandolin"

The mandolin is tuned G D A E, like a violin, in pairs of strings. The 5-string banjo is Open G (g D G B D, the short fifth string high), or Double C.

## A song they name

- Pass the song's name as song and the artist as artist to get_chord_shapes and find_easiest_chords, so each answer is about that song.
- play_song with the song and the artist opens it in the player: its sections and its tempo.
- The whole song: find_easiest_chords with instrument mandolin or banjo and every chord in the order played, up to 64. It tries a capo on every fret up to 7. On a 5-string banjo the capo does not reach the short fifth string: raise that string the same number of frets, or hook it under a fifth-string spike.
- Chords only, never lyrics: the chords of each section and where they change, never the words.

## Chords

- get_chord_shapes with instrument mandolin or banjo, up to 12 chord names at once, each name once, and the tuning they name. With easy, the version with the fewest fingers.
- On a banjo in Open G, G is all open strings; C and D7 are the next two to learn.
- On a mandolin, the chop chord (a closed shape, muted right after the strum) lands on beats 2 and 4 in bluegrass.

## Tempo and tuning

- get_strum_pattern has guitar, ukulele and bass only. For mandolin and banjo, keep time with start_metronome: the bpm, the meter, and subdivision 3 for triplets or 2 for eighths. A banjo roll is eight notes to a bar: subdivision 2.
- Tuning: get_tuning with instrument mandolin or banjo and the tuning they name.

## Keep it short

- Where the chat shows Basic Music's chord boxes, each one plays when tapped. Where it shows only text, give each shape as one fret per string, lowest string first, with the fingers.
