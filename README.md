# Zotero Reading Matrix

A tiny, dependency-free command-line tool that turns a Zotero CSV export into an Excel-friendly reading matrix.

It keeps bibliographic fields while adding blank columns for research questions, contributions, and close-reading notes. The output is UTF-8 with BOM, so it opens cleanly in Excel, including Chinese text.

## Use

1. In Zotero, select items and choose **File → Export** → **CSV**.
2. Run:

```bash
python zotero_matrix.py zotero-export.csv reading-matrix.csv
```

3. Open `reading-matrix.csv` in Excel.

## Fields

The tool maps common Zotero CSV fields to:

- Title, authors, year, journal, DOI, abstract, tags
- Research question, key contribution, reading notes (blank, ready for close reading)

## Check

```bash
python zotero_matrix.py --demo
```

## License

[MIT](LICENSE)
