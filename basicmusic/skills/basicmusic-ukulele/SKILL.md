---
name: basicmusic-ukulele
description: "Ukulele chords, songs, strums and tuning with the Basic Music tools: the chords of a whole song in order with the easiest shapes and a capo, named strums like the island strum at a tempo, and G C E A tuning. Use when someone asks for \"uke chords\", \"ukulele chords for Riptide\", \"how to play Hallelujah on ukulele\", \"easy ukulele songs\", \"ukulele strumming pattern\", or \"how to tune a ukulele\"."
---

# Ukulele with Basic Music

Use this for anything on ukulele. People ask:

- "uke chords for Riptide"
- "how to play Hallelujah on ukulele"
- "easy ukulele chords"
- "a ukulele strumming pattern"
- "how do I tune a uke"

Standard tuning is G C E A with the G string high; get_tuning also has Low G, Baritone (D G B E, a guitar's top four strings) and D tuning.

## A song they name

- Pass the song's name as song and the artist as artist to get_chord_shapes, find_easiest_chords and get_strum_pattern, so each answer is about that song.
- play_song with the song and the artist opens it in the player: its sections, its strum and its tempo.
- The whole song: find_easiest_chords with every chord in the order played, repeats and all, up to 64. It says where a capo makes it easier and which change is the hardest. Give the chords section by section: verse, chorus, bridge.
- Chords only, never lyrics: the chords of each section and where they change, never the words.

## Chords

- get_chord_shapes with instrument ukulele, up to 12 chord names at once, each name once. With easy, the version with the fewest fingers and what it plays instead.
- The hard ones on ukulele are E, Bb and Bm. find_easiest_chords plays an easier version (E7 for E) or finds a capo that avoids them.
- Jazz chords work too: maj7, m7, 9, 13, dim7, m7b5 and aug. Four strings hold four notes at most, so a big chord leaves one out; get_chord_shapes says which notes each shape plays.

## Strum, tempo and tuning

- A named strum with a tempo ("the island strum at 90"): get_strum_pattern with the pattern, the tempo and their chords. The island strum is D - D U - U D U. list_strum_patterns gives the patterns for a meter (4/4, 3/4, 6/8) or a level.
- A click to practise with: start_metronome with the bpm and the meter; subdivision 3 for triplets, 2 for eighths.
- Tuning: get_tuning with instrument ukulele and the tuning they name.

## Keep it short

- Where the chat shows Basic Music's chord boxes, each one plays when tapped. Where it shows only text, give each shape as four frets from the G string to the A string (0003 for C) with the fingers.
- One line of why, then what to play.
