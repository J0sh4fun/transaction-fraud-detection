# LaTeX report

Build the English report from the repository root in PowerShell. The build uses Python 3.11+, Matplotlib 3.7+, Tectonic and Times New Roman. The first build can download the TeX resource bundle.

`python -m pip install "matplotlib>=3.7"`

`.\report\build.ps1`

The PDF is written to `report/build/bao-cao.pdf`. Use `.\report\build.ps1 -Offline` once the TeX resources are cached. `.\report\build.ps1 -Final` also checks for editorial notes before producing the submission copy.

Edit each chapter in `chapters/` and add bibliography entries in `references.bib`. The build generates result tables and the English chart from the saved experiment outputs in `data/`.

## Cover

The cover comes from `cover/cover.docx`. Edit the blank lines for the course, assignment or report type, title and place/year. Add the supervisor, student name, student ID and class after their existing labels. Export the updated first page to `cover/cover.pdf` before compiling again. Keep the original page size on export. LaTeX fits the cover to A4.
