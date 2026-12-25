# How the letters are drawn

Every Tamil letter in Tamilam is crafted on one set of lines, with one set of whites and stroke weights. A part that returns in another letter keeps its size, and at ExtraBold it grows with the rest. The masters are Light 300, Regular 400 and ExtraBold 800; the weights in between are interpolated.

All numbers here are thousandths of the em, the size of the type. The sources are twice as fine, at 2000 units per em, so that a small corner or a flat curve isn't bent by rounding.

## One set of values

| Kind | What it fixes | Value |
|---|---|---|
| Heights | where flat edges sit | body 560, base 0, middle 332 (312 at ExtraBold) |
| Stems | upright strokes | 64 at Light, 86 at Regular, 150 at ExtraBold |
| Bars | level strokes | 56 at Light, 76 at Regular, 116 at ExtraBold |
| Whites | the space inside and between strokes | an open pocket 140, the white under an arch 196, at Regular |
| Bend | the round corner where a stem turns into a bar | outer radius 196 at Regular, 240 at ExtraBold |
| Rings | a few fixed sizes | the white inside each round one is a true circle |
| Tails | one ending for each kind | த ந ற ஹ share one hook; ல ஸ share one arm |

At ExtraBold the walls of the rings are thinner than the stems, so the whites inside them stay open.

## Round at every corner

Where a stem turns into a bar, both edges turn about one centre, so the stroke keeps its weight through the corner. Along the base line this shapes ப ட ம ங and ய, at the top left ங ர ந ள ஈ and ா, and over the short head box of க ச த the arc is smaller. ர and ஏ run out into a leg through a wider one, and that leg ends in a half circle, as those of டி and ஷ do. Before ி and ீ the last stem of ப வ ய ங does not stop at all: it runs on up into the sign, as the round side of ம ழ ல does.

At Regular the outer radius of ப is 35% of the letter's height. In December 2026 I compared this with the variable Tamil families on Google Fonts and Adobe Fonts, and with Adapter Tamil. In all of them the corners of ப and ட are square or nearly so; the softest, Arima and Baloo Thambi 2, measure 6 to 7%. Two fonts of one weight, Aaram and Coiny, round the same corners at about 21%. So Tamilam is, as far as I know, the first variable Tamil font that is round at every corner. A few commercial families that are no longer sold could not be checked. If you know of an earlier one, [tell me](https://github.com/ashwingopalsamy/tamilam/issues).

## One set of end lines

A letter ends on one of ten lines, and each line stands at the same height at every weight.

| Below the base line | | Above the body | |
|---|---|---|---|
| அ | 100 | ூ and ௐ | 740 |
| ர ஏ பு | 200 | இ and the pulli | 780 |
| the long tails: டி ஷ த ற ஞ ழ கு இ | 300 | ெ and ே | 824 |
| the loops of து and பூ | 370 | ி and ீ | 896 |

A flat end stops on its line and a round one passes it by 10, or it would look short; the wide domes of ஒ ஓ ஔ pass it by 20.

## Spacing

The white between every pair of Tamil letters is measured, with the nearest parts weighing most, and kerned at Light, Regular and ExtraBold each by itself. Figures and punctuation are kerned to the Tamil in the same way.

Some letters reach out along the base line or under it: the bar of ட உ ஊ டி டீ, and the loop of ஆ கூ சூ பூ யூ வூ ஙூ. After these the next letter keeps at least 100 away at Regular and 74 at ExtraBold, to within 2, and such pairs are set letter by letter.

## The Latin

The Latin is based on [Figtree](https://github.com/erikdkennedy/figtree) by Erik Kennedy: the weights whose stems match the Tamil, with the outside corners rounded as on the Tamil strokes, and the characters and accents that Figtree lacks.

Figures and the signs that go with them (₹ $ € £ ¥ ¢ % # °) stand 616 high, between ப at 560 and the capitals at 700, so that a year or a price doesn't tower over Tamil words. They are drawn from a heavier Figtree weight, so their strokes stay as thick as the letters'. The OpenType feature `lnum` gives figures as tall as the capitals.

## What inspired it

Tamilam was inspired by Noto Sans Tamil first, then Hind Madurai, and finally Mukta Malar. Beside Mukta Malar, it has round corners, wider letters, a higher middle line, larger and rounder rings, bars nearly as heavy as stems, and tails that end in a plain upright drop. I referred to these fonts; none of their outlines is in Tamilam.

## How it is checked

Before a version goes out, every finished Tamil drawing is measured at Light, Regular and ExtraBold: its edges against the heights, its strokes against the weights, its rings against a circle, its ends against the end lines. Then 488 strings are set with HarfBuzz at all three: every syllable, the joined letters, the traditional forms, and signs with no letter under them. Last come Google Fonts' own checks, which you can run with `make test`.
