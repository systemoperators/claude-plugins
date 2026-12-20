---
name: basicmusic-piano
description: "Piano and keyboard chords with the Basic Music tools: the keys and fingers of each hand, the inversions that move least through a whole song, jazz voicings (maj7, 9, 13, aug, dim) and easier keys. Use when someone asks for \"piano chords for Let It Be\", \"how to play Someone Like You on piano\", \"keyboard chords\", \"left hand for this chord\", \"jazz piano chords\", or \"what notes are in Cmaj7\"."
---

# Piano with Basic Music

Use this for piano and keyboard. People ask:

- "piano chords for Let It Be"
- "how to play Someone Like You on piano"
- "easy piano chords"
- "keyboard chords for these"
- "left hand for this chord"
- "jazz piano voicings"
- "what notes are in Cmaj7"

The piano has no tuning, no capo and no strum here; everything else works.

## A song they name

- Pass the song's name as song and the artist as artist to get_chord_shapes and find_easiest_chords, so each answer is about that song.
- play_song with the song and the artist opens it in the player: its sections and its tempo.
- The whole song: find_easiest_chords with instrument piano and every chord in the order played, up to 64. It picks the inversion of each chord that moves the right hand least, with the note for the left hand. Give the chords section by section: verse, chorus, bridge.
- Chords only, never lyrics: the chords of each section and where they change, never the words.

## Chords

- get_chord_shapes with instrument piano, up to 12 chord names at once, each name once: the keys and fingers for the right hand, the note for the left and the inversion.
- Jazz and color chords work: maj7, m7, 7, 9, maj9, 13, 7#9, 6/9, dim7, m7b5 and aug. explain_chords says why they fit where they are.
- An easier key: transpose_chords moves their chart. Keys with few black keys are C, G, F, A minor, E minor and D minor.

## Rhythm and tempo

- Keep time with start_metronome: the bpm, the meter, and subdivision 3 for triplets or 2 for eighths.
- A plain left and right hand to start: the left hand plays the chord's root on beat one, the right hand plays the chord on each beat. Then the right hand on beats one and three, with the left hand's root and fifth.

## Keep it short

- Where the chat shows Basic Music's keyboard, each chord plays when tapped. Where it shows only text, give the keys from low to high with each finger: 1 is the thumb, 5 the little finger.
