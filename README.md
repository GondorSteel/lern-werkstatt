# lern-werkstatt

Learning materials and small generators for home learning: handwriting, math,
English and science.

## Contents

| Folder | What |
|---|---|
| `handwriting/` | Schönschrift reference page and practice sheets (A4, 4-line ruling) |

More subjects (`math/`, `english/`, `science/`) will be added here.

## Handwriting

Ready-to-print PDFs are in `handwriting/PDFs/`, in four script styles
(`LA`, `SAS`, `VA`, `Grund`):

- `Referenzblatt_<STYLE>.pdf`: one page, for laminating
- `Uebungsblaetter_<STYLE>.pdf`: practice pages

Print on A4 at 100% scale.

To regenerate (needs Docker; runs offline in a locked-down container):

```sh
docker build -t schoenschrift-build handwriting/build
handwriting/build/run.sh LA     # or SAS, VA, Grund
```

## Licences

- Code: [MIT](LICENSE)
- Worksheets and other content: [CC BY-SA 4.0](LICENSE-CONTENT)
- Fonts in `handwriting/fonts/`: [Playwrite](https://github.com/TypeTogether/Playwrite),
  SIL Open Font License 1.1, see `handwriting/fonts/OFL.txt`. They keep their
  own licence.
