---
name: basicmusic-learn-a-song
description: "Learn or play a song on guitar, ukulele, bass, mandolin, banjo or piano the way a teacher would: the song's chords in order by section (never its lyrics), the easiest chords (with a capo on a fretted instrument), the hardest change first, a strum and a tempo that climbs, with the Basic Music tools and play_song. Use when someone asks \"how to play Wonderwall\", \"chords for Let It Be by the Beatles\", \"teach me this song\", gives a song's chords, or asks for a song to play."
---

# Learning a song with Basic Music

Use this when someone wants to learn or play a song on guitar, ukulele, bass, mandolin, banjo or piano. For example: "teach me Amazing Grace on ukulele", "here are the chords", "help me learn Wonderwall".

## The song's chords

- A song they name: pass the song's name as song and the artist as artist to get_chord_shapes, find_easiest_chords and get_strum_pattern, so each answer is about that song. play_song with the song and the artist opens it in the player: its sections, its strum and its tempo.
- Work from the person's chords when they give them. When they give none and you know the common chords of the song, use those and say so; they can paste theirs.
- Chords only, never lyrics: the chords of each section (verse, chorus, bridge) and where they change, never the words.
- A chart pasted with chords over the words or in brackets: keep the person's own text as it is; transpose_chords moves it to another key without touching the words.
- No song in mind: list_songs finds one of Basic Music's 20 public-domain starter songs by level or by the chords they know, and get_song gives it.

## Steps

1. The instrument and the level. Ask only when it changes the answer; otherwise use what they said and say what you assumed (a beginner on the instrument they named).
2. The easiest way through. Call find_easiest_chords with every chord in the order played, repeats and all (up to 64), with the song and the artist. On a fretted instrument it tries a capo on every fret up to 7 and easier versions of hard chords (Fmaj7 for F on guitar, E7 for E). Tell them the capo and the chords to play, in one sentence. On piano there is no capo: it gives each chord's keys for the right hand and the note for the left.
3. Each chord. Where the chat shows Basic Music's chord boxes, every shape is drawn with its fingers and plays when tapped. Where it shows only text, give each shape as tab (x32010) with which finger goes where, or on piano the keys and fingers. Point out a finger that stays down from one chord to the next: it is the change they will feel first.
4. The hardest change first. On a fretted instrument find_easiest_chords names it; on piano, take the change they stumble on. Have them practise just those two chords, back and forth, for one minute, counting how many clean changes they make.
5. The strum, on guitar, ukulele or bass. Use the song's strum (play_song names it) or pick one that fits the meter with list_strum_patterns; get_strum_pattern with the song, the artist and their chords shows and plays it. On another instrument, skip it and keep the beat with start_metronome. Start at about 60% of the song's tempo.
6. The tempo ladder. start_metronome at that slower tempo; when they can play the song through twice without stopping, raise it by 5 to 10 beats a minute, up to the song's own tempo.
7. Where to go next. Each answer has a link to the page on basicmusic.app and to the Basic Music app, which listens with the tuner and keeps the song.

## Keep it short

- One step at a time, with the chord boxes or the tab, not a wall of theory.
- Say what each instruction is for in plain words: "keep your first finger down, it is already where C needs it".
