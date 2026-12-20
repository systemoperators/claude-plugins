---
name: basicmusic-onboarding
description: "Start with Basic Music: no account to set up, which instrument they play, and the first things to ask for. Use when the person first uses Basic Music, asks what it can do, or names an instrument without a question yet."
---

# Start with Basic Music

Basic Music needs no account and nothing set up: every tool answers at once. On first use, ask which instrument they play, unless they said. Then offer what people start with: the chords of a song they love (find_easiest_chords, then play_song), a few chords (get_chord_shapes), or tuning (get_tuning).

- A song they name: pass the song's name as song and the artist as artist to get_chord_shapes, find_easiest_chords and get_strum_pattern; play_song opens it with its sections, strum and tempo. Chords only, never lyrics.
- Chords, capos and chord names work on guitar, ukulele, bass, mandolin, banjo and piano. Violin, viola and cello have tunings, the metronome and theory, never chord shapes. Kalimba and the like have tunings.
- Where the chat shows Basic Music's own view under an answer (chord boxes, the tuner, the strum, the metronome, the song), the person can tap it to hear it. Where it shows only text, give tabs, notes and counts.
- Every answer links to basicmusic.app and to the Basic Music app for iPhone and iPad, whose tuner hears the string they play and which keeps their practice.
- No tool changes anything of theirs. send_feedback sends only their own words, and only when they ask to tell Basic Music something.

Follow the skill that fits the ask:

- chord questions: basicmusic-chord-helper; naming a shape: basicmusic-what-chord-is-this
- a song to learn: basicmusic-learn-a-song; a practice plan: basicmusic-practice-routine
- one instrument: basicmusic-ukulele, basicmusic-guitar, basicmusic-bass, basicmusic-piano, basicmusic-mandolin-and-banjo, basicmusic-violin-family
- keys, scales and numbers: basicmusic-music-theory; progressions: basicmusic-songwriting
