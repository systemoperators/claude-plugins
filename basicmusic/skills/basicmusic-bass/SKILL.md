---
name: basicmusic-bass
description: "Bass guitar with the Basic Music tools: a bass line built from a song's chords (root, fifth, octave, then a walk), where each note sits on the strings, rhythm at a tempo, and 4 and 5 string tunings. Use when someone asks for a \"bass line for these chords\", \"bass notes for Am F C G\", \"how to play Billie Jean on bass\", \"walking bass\", \"drop D bass\", or \"5 string bass tuning\"."
---

# Bass with Basic Music

Use this for bass guitar. People ask:

- "bass line for these chords"
- "how to play Billie Jean on bass"
- "bass notes for Am F C G"
- "what notes does the bass play"
- "drop D bass"
- "5 string bass tuning"

get_tuning has Standard (E A D G), Drop D and 5 Strings (B E A D G). An upright or double bass is tuned E A D G too: get_tuning with instrument bass.

## A song they name

- Pass the song's name as song and the artist as artist to get_chord_shapes, find_easiest_chords and get_strum_pattern, so each answer is about that song.
- play_song with the song and the artist opens it in the player: its sections, its rhythm and its tempo.
- The whole song: find_easiest_chords with instrument bass and every chord in the order played, up to 64. Give the chords section by section: verse, chorus, bridge.
- Give chords and never lyrics. A line you build from the chords is a line that fits them; say it is not the record's own part.

## A bass line from the chords

- The root of each chord on beat one: get_chord_shapes with instrument bass gives each chord's notes and where they sit on the four strings.
- Then build it up, one step at a time: root on every beat; root and fifth; root, fifth and octave; then a walk, a note from the key leading into the next chord's root. get_scale gives the key's notes; explain_chords says the key the chords are in.
- Give each line as tab, string by string with the fret, and the count it falls on.

## Rhythm and tempo

- A named rhythm with a tempo: get_strum_pattern with instrument bass, the pattern ("palm-muted eighths", "down up", "6/8") and the tempo; on bass it is the rhythm the plucking hand plays.
- A click: start_metronome with the bpm and the meter; subdivision 3 for triplets, 2 for eighths.
- Practice the line with start_metronome until each note lands on the click, then raise the bpm by 5.
