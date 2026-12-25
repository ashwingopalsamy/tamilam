<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/logo-dark.png"><img src="documentation/logo-light.png" width="340" alt="Tamilam"></picture></h1>

<p align="center">The first variable Tamil font round at every corner, <a href="documentation/design.md#round-at-every-corner">as far as we know</a>.<br>One file, Light 300 to ExtraBold 800, 514 characters, with Latin to match. Free under the SIL Open Font License.</p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/hero-dark.png"><img src="documentation/hero-light.png" width="820" alt="The word தமிழ்நாடு in Tamilam, heavier letter by letter from Light to ExtraBold, standing in a model of hills, forest, fields, seashore and dry land, with a temple tower on a hill, a coconut grove, a windmill and a Kangeyam bull"></picture></p>

Tamilam is a Tamil typeface for screens and print: body text, headings and interfaces. Where a stem turns into a bar, as in ப ட ம ங ர, the corner is an arc. The white inside each round ring is a true circle, and every stroke end is soft; the slanted legs of ர ஏ டி ஷ end in a half circle. The Latin comes from Figtree, brought close to the Tamil's stem weight and given the same soft corners, so the two scripts sit in one line of text.

See every letter up close, and type your own words, at [tamilam.ashwingopalsamy.in](https://tamilam.ashwingopalsamy.in).

## What's inside

- **Tamil.** All 72 characters of the Tamil block: vowels, consonants, Grantha letters, numerals and signs.
- **Joined letters.** ு and ூ are drawn as one letter with each of the 18 consonants, ி and ீ run on out of round letters such as ம and ல, and க்ஷ and ஸ்ரீ have their own shapes.
- **Traditional forms.** ணா றா னா ணை லை ளை னை in their older shapes, and ணொ ணோ றொ றோ னொ னோ with them, as stylistic set `ss01`.
- **Latin.** Google's Latin Core set, with the accents for writing Tamil in Latin letters. Figures and punctuation are kerned to the Tamil.
- **Weights.** One axis, `wght`, with Light, Regular, Medium, SemiBold, Bold and ExtraBold named on it.

| File | Size | For |
|---|---|---|
| [`Tamilam[wght].ttf`](<fonts/variable/Tamilam[wght].ttf>) | 310 KB | Desktop apps, Android |
| [`Tamilam[wght].woff2`](<fonts/webfonts/Tamilam[wght].woff2>) | 126 KB | Websites |

## Six weights

Classical Tamil love poetry is set in five landscapes. The picture at the top gives each its own letter and colour, and the word grows heavier in even steps, from Light in the hills to ExtraBold on the dry land. What stands on them is from Kongu Nadu, the country around Coimbatore: the gate tower of Marudhamalai with its seven storeys, a coconut grove, a windmill and a Kangeyam bull.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/weights-dark.png"><img src="documentation/weights-light.png" width="820" alt="யாதும் ஊரே யாவரும் கேளிர் set at Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700 and ExtraBold 800"></picture></p>

## Every letter

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/letters-dark.png"><img src="documentation/letters-light.png" width="820" alt="The chart of all 247 Tamil letters: vowels down the side, consonants along the top"></picture></p>

The letters share one set of lines. Rings come in a few fixed sizes, and the white inside each round one is a true circle. [How the letters are drawn →](documentation/design.md)

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/rings-dark.png"><img src="documentation/rings-light.png" width="820" alt="The word வள்ளுவம் on the lines it was drawn on, with a circle marked inside each ring"></picture></p>

## In use

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/everyday-dark.png"><img src="documentation/everyday-light.png" width="820" alt="A road sign to Coimbatore, Pollachi and Kangeyam, a kilometre stone for Kovai with its 12 in Tamil numerals, a phone with the weather around Coimbatore and a copy of the Thirukkural, all set in Tamilam"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/text-dark.png"><img src="documentation/text-light.png" width="820" alt="The chapter நாடு of the Thirukkural, couplets 731 to 740, at reading size"></picture></p>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/latin-dark.png"><img src="documentation/latin-light.png" width="820" alt="The word எழுத்து beside eḻuttu, and Kural 1 in Tamil beside G. U. Pope's English translation of 1886"></picture></p>

## Traditional forms

Tamil Nadu's script reform of 1978 replaced these joined shapes. Turn on `ss01` to bring them back when you set older texts. The large words have it on, the small ones off.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="documentation/forms-dark.png"><img src="documentation/forms-light.png" width="820" alt="Words with the traditional forms above the same words in the modern forms"></picture></p>

## Use it

Download the zip from the [latest release](https://github.com/ashwingopalsamy/tamilam/releases/latest). On a Mac or on Windows, open `Tamilam[wght].ttf` and install it. On Linux, copy it to `~/.local/share/fonts`. On a website:

```css
@font-face {
  font-family: "Tamilam";
  src: url("Tamilam[wght].woff2") format("woff2");
  font-weight: 300 800;
  font-display: swap;
}

body { font-family: "Tamilam", sans-serif; }
.traditional { font-feature-settings: "ss01"; }
```

## Build it

```bash
git clone https://github.com/ashwingopalsamy/tamilam
cd tamilam
make
```

This needs [uv](https://docs.astral.sh/uv). It installs the pinned tools and builds the files in [`fonts/`](fonts) from the masters in [`sources/`](sources): three UFOs, Light, Regular and ExtraBold, and a designspace. From a full clone, the same sources give the same file.

## Help

If a letter looks wrong to you, [say so](https://github.com/ashwingopalsamy/tamilam/issues/new?template=letter.yml). [How to contribute →](CONTRIBUTING.md)

## Credits

- **Design:** [Ashwin Gopalsamy](https://ashwingopalsamy.in), with AI assistance. Reviewed round after round, with corrections sketched by hand over the letters.
- **Latin:** based on [Figtree](https://github.com/erikdkennedy/figtree) by Erik Kennedy, under the same licence.
- **Tamil:** inspired by [Noto Sans Tamil](https://github.com/notofonts/tamil) first, then [Hind Madurai](https://github.com/itfoundry/hind-madurai), and finally [Mukta Malar](https://github.com/EkType/Mukta). They are my favourite Tamil fonts, and I referred to them while designing a typeface for today's digital and agentic AI era. Every letter is crafted on Tamilam's own lines and weights; no outline is copied.
- **Texts in the pictures:** the Thirukkural, Purananuru 192, and G. U. Pope's translation of 1886.

## Licence

The fonts, their sources and the build script are under the [SIL Open Font License 1.1](OFL.txt). Use the fonts in anything, free or sold; don't sell the font files by themselves. The pictures in [`documentation/`](documentation) are under [CC BY-SA 4.0](documentation/image-license.txt).
