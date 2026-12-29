# Building the methods note

[config.yaml](config.yaml) lists the sections in reading order.
[references.bib](references.bib) identifies the public audit revision that
the note describes. The note uses the [repository standard](../repository-standard.md).

Install Python 3.11 or later, PyYAML, Pandoc and XeLaTeX. Use a separate
[public repository template](https://github.com/docxology/template_docxology_public/tree/e410c80a3a4d332ed1c069313ec712b783219ad7)
checkout at the linked revision. Set `TEMPLATE_PUBLIC` to that checkout
and run these commands from this audit's root.

```sh
renderer="${TEMPLATE_PUBLIC:?set the checkout path}/scripts/render_manuscript.py"
python3 "$renderer" --root . --formats md,html,pdf
python3 "$renderer" --root . --check
test -s output/manuscript/manuscript.pdf
```

Review the combined Markdown, HTML and PDF under `output/manuscript/`.
Compare the section order and source links. If the renderer reports a
skipped format, the requested build is incomplete. Keep generated readers
and the render manifest out of version control. The separate
[verification instructions](../verification.md) cover the audit checks.
