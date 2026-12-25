# Contributing

## Report a letter that looks wrong

Corrections from people who read and write Tamil every day are the most useful of all. Open a [letter report](https://github.com/ashwingopalsamy/tamilam/issues/new?template=letter.yml) with the word, a screenshot, and what looks wrong. A photo of the shape you expect, printed or by hand, helps most.

## Change a letter

The masters are three UFOs in [`sources/`](sources), Light, Regular and ExtraBold, joined by `Tamilam.designspace`. Any editor that opens a designspace will do, such as Fontra, RoboFont or Glyphs. To build the fonts you need [uv](https://docs.astral.sh/uv).

```bash
git clone https://github.com/ashwingopalsamy/tamilam
cd tamilam
make            # builds fonts/ from sources/
make test       # Google Fonts' own checks; needs Fontspector
```

- Draw the letter in all three masters, with the same points in the same order, or it can't change with the weight.
- Keep to the heights and weights in [How the letters are drawn](documentation/design.md).
- Leave overlapping strokes as they are. The build keeps them, and they make the weights in between clean.
- Look at the letter in words at Light, Regular and ExtraBold, not only by itself.
- Never bring in an outline from another font.

## Pull requests

Keep a pull request to one change, and show the letter before and after. Commit the files in `fonts/` that the build changed. Use [Conventional Commits](https://www.conventionalcommits.org) for titles, such as `fix: open the counter of ஞ`.

The masters are exported from drawings I keep outside this repo. So I redraw an accepted change there, and it comes back with the next version. Your name goes into [`CONTRIBUTORS.txt`](CONTRIBUTORS.txt). By contributing, you put your work under the [SIL Open Font License 1.1](OFL.txt).
