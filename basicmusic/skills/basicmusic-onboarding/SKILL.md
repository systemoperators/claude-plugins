---
name: basicmusic-onboarding
description: "Basic Music for someone new: what the Mac, iPhone and iPad app does (a tuner, a metronome, chords, songs, practice and beats), where to get it, which instrument they play, and the first things to ask for in the chat. Use when the person first uses Basic Music, asks what it can do or where to get the app, or names an instrument without a question yet."
---

# Start with Basic Music

Basic Music is a tuner, metronome and chord book. The app names the string you play and says which way to turn it, keeps the beat, and shows the easiest chords for a song. Every instrument and tuning is free and works offline. There are no ads, no sign-in and no subscription. In the chat, the same chord engine answers with shapes, capos, tunings, strums, a metronome and 20 songs to play.

## The apps

- Basic Music, on Mac and iPhone: a tuner, chords and a metronome for any instrument.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6840049325?platform=mac&pt=128232389&ct=basicmusic-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6840049325?pt=128232389&ct=basicmusic-plugin
  - Site: https://basicmusic.app/?ref=basicmusic-plugin
  - Free and Pro: https://basicmusic.app/pro

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## In the chat

Basic Music needs no account and nothing set up: every tool answers at once, and everything in the chat is free. On first use, ask which instrument they play, unless they said. Then offer what people start with: the chords of a song they love (find_easiest_chords, then play_song), a few chords (get_chord_shapes), or tuning (get_tuning).

- A song they name: pass the song's name as song and the artist as artist to get_chord_shapes, find_easiest_chords and get_strum_pattern; play_song opens it with its sections, strum and tempo. It gives chords and never lyrics.
- Chords, capos and chord names work on guitar, ukulele, bass, mandolin, banjo and piano. Violin, viola and cello have tunings, the metronome and theory but no chord shapes. Kalimba, guzheng, erhu and pipa have tunings.
- Where the chat shows Basic Music's own view under an answer (chord boxes, the tuner, the strum, the metronome, the song), the person can tap it to hear it. Where it shows only text, give tabs, notes and counts.
- Every answer links to basicmusic.app and to the Basic Music app, whose tuner hears the string they play and which keeps their practice.
- No tool changes anything of theirs. send_feedback sends only their own words, and only when they ask to tell Basic Music something.

## First things to try

- "How do I play Am, F, C and G on ukulele?" shows each shape with the fingers.
- "My song is Bb, F, Gm, Eb on guitar and I can't play barre chords yet" finds a capo and easier chords.
- "How do I tune a mandolin?" gives each string's note to match by ear.

## Follow the skill that fits the ask

- chord questions: basicmusic-chord-helper; naming a shape: basicmusic-what-chord-is-this
- a song to learn: basicmusic-learn-a-song; a practice plan: basicmusic-practice-routine
- one instrument: basicmusic-ukulele, basicmusic-guitar, basicmusic-bass, basicmusic-piano, basicmusic-mandolin-and-banjo, basicmusic-violin-family
- keys, scales and numbers: basicmusic-music-theory; progressions: basicmusic-songwriting
- the app: basicmusic-tuner, basicmusic-mac, basicmusic-beats, basicmusic-listen-to-me, basicmusic-ipad-and-duo, and basicmusic-pro for what is free and what needs Pro
