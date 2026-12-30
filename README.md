# lern-werkstatt

Learning materials and small generators for home learning: handwriting, math,
English and science.

## Contents

| Folder | What |
|---|---|
| `schoenschrift/` | Schönschrift reference page and practice sheets (A4, 4-line ruling) |
| `mathe/` | Math topics for grades 1–6 (`themen.md`); worksheets to follow |

More subjects will be added as `englisch/` and `sachunterricht/` (science).

**Language convention:** everything generated for the child (worksheets, topic
lists, file and folder names of the content) is in German. Documentation and
build instructions, like this README, are in English.

The exception is English as a subject (`englisch/`): its exercise text is in
English, while folder and file names stay German.

**Workflow:** all changes go through pull requests, never directly to `main`.

## Handwriting

Ready-to-print PDFs are in `schoenschrift/Druckvorlagen/`, in four script styles
(`LA`, `SAS`, `VA`, `Grund`):

- `Referenzblatt_<STYLE>.pdf`: one page, for laminating
- `Uebungsblaetter_<STYLE>.pdf`: practice pages

Print on A4 at 100% scale.

To regenerate (needs Docker; runs offline in a locked-down container):

```sh
docker build -t schoenschrift-build schoenschrift/build
schoenschrift/build/run.sh LA     # or SAS, VA, Grund
```

## Licences

- Code: [MIT](LICENSE)
- Worksheets and other content: [CC BY-SA 4.0](LICENSE-CONTENT)
- Fonts in `schoenschrift/fonts/`: [Playwrite](https://github.com/TypeTogether/Playwrite),
  SIL Open Font License 1.1, see `schoenschrift/fonts/OFL.txt`. They keep their
  own licence.
