---
name: basicmusic-practice-routine
description: "Plan a daily practice routine from the minutes someone has, with the Basic Music tools: on guitar or ukulele, tuning, a warm-up, one-minute chord changes, a strum and a song; on piano, a warm-up, chord changes and a song. Use when someone asks what to practise, how to get better at their instrument, or wants a routine for the minutes they have."
---

# A practice routine with Basic Music

Use this when someone asks what to practise, how to get better at an instrument, or wants a routine for the minutes they have. For example: "what should I practise today on guitar", "I have 10 minutes a day for ukulele".

## The day's minutes on guitar or ukulele, the way the Basic Music app plans them

- Tune first, under a minute: get_tuning gives the notes. Where the chat shows Basic Music's tuner, it plays each string's note to tune by.
- A warm-up, about a fifth of the time: one finger a fret, 1 2 3 4 on every string, slowly, with start_metronome at 60 (subdivision 3 for triplets once that is easy).
- One-minute chord changes, about two fifths: two chords from the level they are at, back and forth for one minute, counting the clean changes. The app's first chords: D and A on guitar, C and Am on ukulele. get_chord_shapes draws them. Write the count down; next time, beat it. The app's goal is 30 clean changes a minute.
- A strum, about a fifth: the pattern of their level (list_strum_patterns with level), played on the same chords with get_strum_pattern, starting slow.
- A song to finish, the rest: a song they love, played through once. Pass its name as song and the artist as artist to find_easiest_chords, and play_song opens it with its sections, strum and tempo. With no song in mind, a starter song that uses only chords they know (list_songs with chords).

## On piano

get_tuning and get_strum_pattern have no piano, so a piano day has no tuning and no strum; their minutes go to the changes and the song.

- A warm-up: the app's Hanon No. 1, fingers 1 2 3 4 5 4 3 2, a step higher each bar, slow and even, with start_metronome at 60.
- One-minute chord changes: the app starts with C and G. get_chord_shapes with instrument piano gives the keys and the fingers of each hand.
- A song: one they love, with find_easiest_chords (instrument piano, the song and the artist) and play_song; or a starter song from list_songs and get_song.

## Levels

- The strum levels on guitar and ukulele: 1: All Downs; three chords. 2: Down Up. 3: the Island Strum. 4: the Waltz in 3/4. 5: 6/8. 6: the Chuck and Swing. list_strum_patterns with level gives the patterns up to it.
- Move up a level when the one-minute changes pass 30 and the strum holds at the song's tempo.

## Keep it honest

- Short and every day beats long and once a week; say so.
- Ask what they want to play: a song they love is the best reason to practise. Its chords go through find_easiest_chords with the song and the artist. Chords only, never lyrics.
- The Basic Music app keeps the counts and the minutes; in the chat, the person keeps them.
