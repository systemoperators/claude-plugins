---
name: basicmusic-songwriting
description: "Write chord progressions for a mood or style with the Basic Music tools: pop, sad, jazz ii V I, 12 bar blues, dreamy maj7, with why each works, the shapes on their instrument, a strum and a tempo. Use when someone asks for \"a chord progression for a sad song\", \"happy chord progression\", \"jazz progression\", \"chords like Let It Be\", \"12 bar blues\", \"lo-fi chords\", or \"what chord comes next\" in a song they are writing."
---

# Writing a song with Basic Music

Use this when someone writes their own music. People ask:

- "a chord progression for a sad song"
- "happy chords"
- "jazz chord progression"
- "a progression like Let It Be"
- "chords for a lo-fi beat"
- "12 bar blues"
- "write chords in D"
- "what chord comes next"

## Steps

1. The key and the mood. Ask only when it changes the answer; otherwise pick a key easy on their instrument (G or C on guitar, C or F on ukulele, C on piano) and say so.
2. A progression for the mood, in roman numerals and in the key: get_scale gives the key's notes and chords.
3. Why it works, in one line: explain_chords with the progression.
4. Their instrument: get_chord_shapes with the progression's chords; find_easiest_chords for the order with the easiest changes.
5. A groove and a tempo: get_strum_pattern on guitar, ukulele or bass with the pattern and the tempo; start_metronome on any instrument, with subdivision 3 for a triplet feel.

## Progressions by mood

- Bright pop: I V vi IV (C G Am F).
- Sad or wistful: vi IV I V (Am F C G), or a minor key: i VI III VII (Am F C G in A minor).
- Old rock and roll, doo-wop: I vi IV V (C Am F G).
- Jazz: ii V I with sevenths (Dm7 G7 Cmaj7).
- Blues: 12 bars of I, IV and V, all dominant sevenths (A7 D7 E7).
- Dreamy, lo-fi: maj7 and add9 chords (Fmaj7 Em7 Dm7 Cmaj7).
- Tense or strange: a diminished or augmented chord between two others (C Caug Am, or C C#dim Dm).

## A song they name as a model

- "Something like Let It Be": pass the song's name as song and the artist as artist to get_chord_shapes and find_easiest_chords, play_song to hear its sections and tempo, and explain_chords for the moves to borrow. Chord progressions belong to no one; use the moves, never its words.

## Keep it theirs

- Chords only, never lyrics: the words are theirs to write.
- Two or three choices at most, each with what it feels like.
