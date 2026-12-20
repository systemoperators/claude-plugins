---
name: basicmusic-guitar
description: "Guitar chords, songs, capo, strums and tunings with the Basic Music tools: the chords of a whole song in order with the easiest shapes, a capo instead of barre chords, jazz chords, named strums at a tempo, and drop D, DADGAD and open tunings. Use when someone asks for \"guitar chords for Wonderwall\", \"how to play Wish You Were Here on guitar\", \"easy guitar chords\", \"what capo\", \"no barre chords\", \"drop D\", or \"guitar strumming pattern\"."
---

# Guitar with Basic Music

Use this for anything on guitar. People ask:

- "guitar chords for Wonderwall"
- "how to play Wish You Were Here on guitar"
- "easy guitar chords"
- "what capo for this song"
- "no barre chords"
- "drop D chords"
- "a strumming pattern for this song"

get_tuning has Standard (E A D G B E), Drop D, Half Step Down, DADGAD, Open G, Open D and Drop C.

## A song they name

- Pass the song's name as song and the artist as artist to get_chord_shapes, find_easiest_chords and get_strum_pattern, so each answer is about that song.
- play_song with the song and the artist opens it in the player: its sections, its strum and its tempo.
- The whole song: find_easiest_chords with every chord in the order played, repeats and all, up to 64. It tries a capo on every fret up to 7, swaps easier versions for hard chords (Fmaj7 for F, E7 for E), names the hardest change and the finger that stays down. Give the chords section by section: verse, chorus, bridge.
- A song played a half step down: find_easiest_chords with tuned_down, or the tuning Half Step Down.
- Chords only, never lyrics: the chords of each section and where they change, never the words.

## Chords

- get_chord_shapes with up to 12 chord names at once, each name once, and the tuning they name. With easy, the version with no barre and at most three fingers, and what it plays instead.
- F is a barre, one finger across all six strings. Start with Fmaj7 (xx3210) or the small F (xx3211).
- Jazz chords work too: maj7, m7, 9, 13, 7#9, dim7, m7b5 (half-diminished) and aug. get_chord_shapes gives each with its notes.
- Capo or a new key: transpose_chords moves their chart to another key and says the capo that keeps the shapes they know.

## Strum, tempo and tuning

- A named strum with a tempo ("folk strum at 100"): get_strum_pattern with the pattern, the tempo, their chords and instrument guitar. list_strum_patterns gives the patterns for a meter (4/4, 3/4, 6/8) or a level.
- A click to practise with: start_metronome with the bpm and the meter; subdivision 3 for triplets, 2 for eighths.
- Tuning: get_tuning with the tuning they name.

## Keep it short

- Where the chat shows Basic Music's chord boxes, each one plays when tapped. Where it shows only text, give each shape as tab from the low E string (x32010 for C) with the fingers.
- One line of why, then what to play.
