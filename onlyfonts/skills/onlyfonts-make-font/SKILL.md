---
name: onlyfonts-make-font
description: "Making a new font with OnlyFonts, for a brand, a logo, a sign or the look of a website: trying a free font first, writing a description that gives good letters, what it costs in credits, and putting the finished font to work. Use when someone wants letters nobody else has, asks to make or generate a font, asks what a made font costs, or asks about the fonts they made."
---

# Make a font

OnlyFonts can draw a new font from a description. The person gets a TrueType file (.ttf) that is theirs to use anywhere, in things they sell too. Making one needs their OnlyFonts account, so the first of these tools asks them to sign in. Finding free fonts and icons never does.

- create_font makes a font. It costs credits.
- get_made_font says how a font is coming along and gives the link to its file.
- list_made_fonts shows the fonts they have made.
- get_credit_balance says how many credits they have and what each kind of font costs.

## 1. Learn what it is for

Look at what is already there before asking: the site's stylesheet and colors, a logo, a menu, the words on the page. Then ask only for what is missing. Two things decide the letters: the exact words that will be set, and how those words should feel.

## 2. See if a free font does it

A free font is the right answer for most text. Paragraphs, buttons, tables and anything small should be set in a tested family with several weights. Call search_fonts with their words first (onlyfonts-fonts).

A made font earns its place in a few large words: a name, a logo, a sign, a headline, packaging. Say which case theirs is. If a free font fits, say so, and spend nothing.

## 3. Describe the letters

create_font takes a description in prompt. Describe the shapes of the letters, because the kind of business says too little. Good descriptions name four or five of these:

- weight: hairline, light, medium, heavy, very heavy
- width: narrow, normal, wide
- ends of the strokes: round, square, sharp, with serifs, brushed
- contrast: even strokes, or thick and thin ones
- shape: tall, squat, geometric, hand drawn, slanted
- mood: calm, playful, strict, old, loud

"chunky rounded letters with soft ends, slightly squat, playful, even strokes" works. "a font for my ice cream shop" leaves everything to chance.

Name no typeface, brand or living designer in the description. Describe what they like about it.

Put the exact words in words. They name the font and decide which letters it needs.

## 4. Know its limits

- A font has one weight. There is no bold or italic beside it.
- The plain font has English letters, numbers and simple punctuation. It has no accents and no signs like & $ @ % ( ). Words that need them get the larger font, which costs more. Pass the exact words the person will write as words, and the right font is chosen.
- Greek letters come in a font of their own that has no Latin letters. Japanese, Chinese, Arabic and Hebrew cannot be made.

## 5. Ask, make, follow

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

After the yes, the font takes about a minute. Then call get_made_font with its id for the link to the file. The link works for a day; the font stays on its page. A font that fails gives its credits back.

## 6. Put it to work

Set the person's own words in it first, large, and look at them. Pair it with a plain free family for the rest of the text: search_fonts finds one and get_font_css loads it.

On a website, keep the file with the site's own files and load it once:

```css
@font-face {
  font-family: "Scoops";
  src: url("/fonts/Scoops.ttf") format("truetype");
  font-display: swap;
}
h1 { font-family: "Scoops", system-ui, sans-serif; font-weight: 400; }
```

Set font-weight to 400, since the font has one weight and a browser would fake a bold. Never link the download address from a page: it stops working after a day.

If the letters are not right, say what to change and offer another. Each new font costs credits again, so change the description first, two or three words at a time.
