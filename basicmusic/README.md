# Basic Music

Basic Music helps you play guitar, ukulele, bass, mandolin, banjo and piano, with the same chord engine as the Basic Music app.

Ask how to play a chord and see every chord for your instrument with the easiest fingers. Tap one to hear it.

Give a song's chords and see the easiest way through it: where to put a capo, easier versions of hard chords, the finger that stays down and where the next one goes. Move a song to any key, or ask what a shape is called.

Ask how to tune an instrument and hear each string's note: guitar, ukulele, bass, violin, viola, cello, mandolin, banjo, kalimba and more, with the usual tunings for each.

Learn a strumming pattern and hear it played on your chords, start a metronome with an accented first beat, or play one of 20 songs old enough to belong to everyone, with their words and chords, easiest first.

No account, no ads. Every answer links to basicmusic.app and to the Basic Music app for iPhone and iPad, whose tuner hears the string you play.

## What the plugin holds

- one MCP server, Basic Music, at https://mcp.basicmusic.app/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - basicmusic-bass: Bass guitar with the Basic Music tools: a bass line built from a song's chords (root, fifth, octave, then a walk), where each note sits on the strings, rhythm at a tempo, and 4 and 5 string tunings. Use when someone asks for a "bass line for these chords", "bass notes for Am F C G", "how to play Billie Jean on bass", "walking bass", "drop D bass", or "5 string bass tuning".
  - basicmusic-chord-helper: Answer chord questions in plain words: how to play a chord (jazz, maj7, 9, aug and dim too), why F is hard, capo or transpose, what a chord name means, with the Basic Music tools. Use when someone asks "how do I play F", "chord chart for", "easy version of Bm", "capo or transpose", what a chord name means, or what notes a tuning has.
  - basicmusic-guitar: Guitar chords, songs, capo, strums and tunings with the Basic Music tools: the chords of a whole song in order with the easiest shapes, a capo instead of barre chords, jazz chords, named strums at a tempo, and drop D, DADGAD and open tunings. Use when someone asks for "guitar chords for Wonderwall", "how to play Wish You Were Here on guitar", "easy guitar chords", "what capo", "no barre chords", "drop D", or "guitar strumming pattern".
  - basicmusic-learn-a-song: Learn or play a song on guitar, ukulele, bass, mandolin, banjo or piano the way a teacher would: the song's chords in order by section (never its lyrics), the easiest chords (with a capo on a fretted instrument), the hardest change first, a strum and a tempo that climbs, with the Basic Music tools and play_song. Use when someone asks "how to play Wonderwall", "chords for Let It Be by the Beatles", "teach me this song", gives a song's chords, or asks for a song to play.
  - basicmusic-mandolin-and-banjo: Mandolin and banjo chords, songs and tunings with the Basic Music tools: the easiest shapes through a whole song, a capo (with the banjo's fifth string), bluegrass chop timing, open G and double C banjo, and G D A E mandolin. Use when someone asks for "mandolin chords", "banjo chords for Wagon Wheel", "how to play Man of Constant Sorrow on banjo", "bluegrass chords", "open G banjo", or "how to tune a mandolin".
  - basicmusic-music-theory: Music theory in plain words with the Basic Music tools: keys, scales and modes, why chords fit, transposing, capo math, roman numerals and Nashville numbers, with get_scale and explain_chords. Use when someone asks "what key is this song in", "what scale goes with these chords", "why do these chords work", "transpose to G", "what capo to play in A", "roman numerals", "Nashville number system", or "relative minor".
  - basicmusic-onboarding: Start with Basic Music: no account to set up, which instrument they play, and the first things to ask for. Use when the person first uses Basic Music, asks what it can do, or names an instrument without a question yet.
  - basicmusic-piano: Piano and keyboard chords with the Basic Music tools: the keys and fingers of each hand, the inversions that move least through a whole song, jazz voicings (maj7, 9, 13, aug, dim) and easier keys. Use when someone asks for "piano chords for Let It Be", "how to play Someone Like You on piano", "keyboard chords", "left hand for this chord", "jazz piano chords", or "what notes are in Cmaj7".
  - basicmusic-practice-routine: Plan a daily practice routine from the minutes someone has, with the Basic Music tools: on guitar or ukulele, tuning, a warm-up, one-minute chord changes, a strum and a song; on piano, a warm-up, chord changes and a song. Use when someone asks what to practise, how to get better at their instrument, or wants a routine for the minutes they have.
  - basicmusic-songwriting: Write chord progressions for a mood or style with the Basic Music tools: pop, sad, jazz ii V I, 12 bar blues, dreamy maj7, with why each works, the shapes on their instrument, a strum and a tempo. Use when someone asks for "a chord progression for a sad song", "happy chord progression", "jazz progression", "chords like Let It Be", "12 bar blues", "lo-fi chords", or "what chord comes next" in a song they are writing.
  - basicmusic-ukulele: Ukulele chords, songs, strums and tuning with the Basic Music tools: the chords of a whole song in order with the easiest shapes and a capo, named strums like the island strum at a tempo, and G C E A tuning. Use when someone asks for "uke chords", "ukulele chords for Riptide", "how to play Hallelujah on ukulele", "easy ukulele songs", "ukulele strumming pattern", or "how to tune a ukulele".
  - basicmusic-violin-family: Violin, fiddle, viola and cello with the Basic Music tools: tuning each string, a metronome with triplets, scales and a piece's key. These instruments have no frets, so never chord shapes. Use when someone asks "how to tune a violin", "violin string notes", "cello tuning", "viola strings", "metronome for violin practice", "G major scale on violin", or what key a piece is in.
  - basicmusic-what-chord-is-this: Name a chord from a shape with the Basic Music tools: frets or tab ("x32010"), fingers described in words, or notes, on guitar, ukulele, bass, mandolin or banjo, with find_chord_name. Use when someone asks "what chord is x32010", "what chord am I playing", "name this chord", "what is 0003 on ukulele", "chord finder", or "what chord is C E G".

## Install

In Claude, add Basic Music from the directory. In Claude Code:

```
/plugin install basicmusic --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.basicmusic.app/mcp only when you ask for something Basic Music does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://basicmusic.app/mcp
- Privacy policy: https://basicmusic.app/privacy
- Terms: https://basicmusic.app/terms
- Support: https://basicmusic.app/support

By system operator (System Operator LLC). MIT license.
