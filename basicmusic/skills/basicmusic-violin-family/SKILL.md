---
name: basicmusic-violin-family
description: "Violin, fiddle, viola and cello with the Basic Music tools: tuning each string, a metronome with triplets, scales and a piece's key. These instruments have no frets, so never chord shapes. Use when someone asks \"how to tune a violin\", \"violin string notes\", \"cello tuning\", \"viola strings\", \"metronome for violin practice\", \"G major scale on violin\", or what key a piece is in."
---

# Violin, viola and cello with Basic Music

Use this for the violin, fiddle, viola and cello. People ask:

- "how to tune a violin"
- "violin string notes"
- "cello tuning"
- "viola strings"
- "a metronome for violin practice"
- "the G major scale on violin"
- "what key is this piece in"

The violin is G D A E, the viola and cello are C G D A, the cello an octave below the viola. A double bass is E A D G: get_tuning with instrument bass.

These instruments have no frets, so Basic Music gives no chord shapes for them. Never call get_chord_shapes, find_easiest_chords or find_chord_name for a violin, viola or cello; use tuning, the metronome and theory.

## Tuning

- get_tuning with instrument violin, viola or cello gives each string's note and pitch in Hz, A at 440 Hz.
- Tune the A string first, then each string against it: two strings a fifth apart sound clean together when both are in tune.

## A piece or a song they name

- play_song with the song and the artist opens it in the player: its sections and its tempo.
- Its key and scale: explain_chords with its chords says the key; get_scale gives that key's notes. Say which open strings are in the scale.
- Give chords and never lyrics.

## Scales and practice

- A scale in a key ("D major", "A minor", "G melodic minor"): get_scale gives its notes from the root.
- A click: start_metronome with the bpm and the meter; subdivision 3 for triplets, 2 for eighths, 4 for sixteenths. Start a passage slow and raise the bpm by 5 when it is clean twice in a row.
