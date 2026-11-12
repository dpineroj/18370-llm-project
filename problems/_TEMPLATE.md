---
# Problem transcription template.
#
# `python -m tools init` copies this into problems/<tier>/NN.md and fills in
# `tier` and `number`. Generated files do not keep these comments; the allowed
# values are listed here and enforced by tools/schema.py.
#
# Body (below the closing ---): the full problem statement, copied exactly
# from the page image in problems/_pages/, with all math in LaTeX: inline
# $...$, display math between $$ lines. Leave it empty until transcribed.
# Never copy text from the PDF's text layer: it loses the math.
tier: easy            # easy | medium | hard
number: 1             # 1-7 (easy), 1-68 (medium), 1-72 (hard)
source_page: null     # page number in problems.pdf (= problems/_pages/page-NN.png)
has_figure: false     # depends on a figure
figure_notes: ""      # text description of the figure, written during transcription
computational: false  # marked "Computational exercise"
transcription_status: todo   # todo | transcribed | double_checked
---
