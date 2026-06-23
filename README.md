# ConverInk

A desktop GUI to convert any document to Markdown powered by [Microsoft MarkItDown](https://github.com/microsoft/markitdown).

> Not affiliated with, endorsed, or sponsored by Microsoft Corporation.
> MarkItDown is a trademark of Microsoft Corporation.

<p align="center">
  <img src="icon_original.png" alt="ConverInk Icon" width="120">
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#supported-formats">Formats</a> •
  <a href="#installation">Installation</a> •
  <a href="#build-from-source">Build</a> •
  <a href="#download">Download</a> •
  <a href="#license">License</a>
</p>

---

## Features

- 🎨 **Modern Dark UI** — Sleek violet-themed interface built with tkinter
- ⚡ **One-Click Conversion** — Select a file, click convert, get Markdown
- 👁️ **Live Preview** — View the converted Markdown output instantly
- 💾 **Export to `.md`** — Save the result as a Markdown file
- 🧵 **Non-Blocking** — Conversions run in background threads, UI stays responsive
- 📦 **Standalone `.exe`** — No Python installation required for end users

## Supported Formats

| Category | Extensions |
|---|---|
| Documents | `.pdf` `.docx` `.pptx` `.xlsx` `.xls` `.rtf` |
| Web | `.html` `.htm` `.xml` `.json` |
| Text | `.txt` `.csv` `.md` `.rst` |
| Images | `.jpg` `.jpeg` `.png` `.gif` `.bmp` `.tiff` `.webp` |
| Audio | `.wav` `.mp3` |
| Archives | `.zip` `.epub` |

> Powered by [Microsoft MarkItDown](https://github.com/microsoft/markitdown) — see [Acknowledgements](#acknowledgements).

## Download

You can download the pre-built Windows executable from the [Releases](../../releases) page.

No Python installation required — just download and run `ConverInk.exe`.

## Installation

If you prefer running from source:

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/converink.git
cd converink

# Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

## Build from Source

To build the standalone `.exe` with the embedded icon:

```bash
pip install pyinstaller
pyinstaller main.spec
```

The output executable `ConverInk.exe` will be generated directly in the root folder of the project.

## Screenshots

<p align="center">
  <em>Coming soon</em>
</p>

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

## Acknowledgements

This project uses [**Microsoft MarkItDown**](https://github.com/microsoft/markitdown), licensed under the MIT License.

> Copyright (c) Microsoft Corporation.
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

## Disclaimer

**This project is not affiliated with, endorsed, or sponsored by Microsoft Corporation.**
MarkItDown is a trademark of Microsoft Corporation. This application is an independent, community-built graphical interface that uses the official `markitdown` Python package as a dependency.

---

## Checklist disponibilità da fare tu prima di pubblicare

Non posso verificare in tempo reale, quindi prima di fissare il nome fai questi controlli manuali:

- **GitHub**: cerca `github.com/<tuo-username>/<nome>` e la ricerca globale su github.com per evitare omonimie con repo popolari.
- **PyPI** (se pubblicherai un pacchetto Python): `pypi.org/project/<nome>` — deve dare 404.
- **npm** (se TypeScript/JS): `npmjs.com/package/<nome>` — deve dare "package not found".
- **Domini**: controlla `.dev`, `.io`, `.app`, `.com` su un registrar (es. Namecheap, Porkbun). Per un progetto personale spesso basta `<nome>.dev` o usare GitHub Pages.
- **Google**: `"<nome>" markdown` per vedere se esiste già qualcosa con quel nome nel mondo conversione documenti.
- **Reddit / HN**: cerca il nome per evitare di pestare i piedi a un progetto community esistente.
