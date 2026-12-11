# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Research Question

{{ cookiecutter.research_question }}

This project starts an investigation. Results and conclusions are pending. See
[TODO.md](TODO.md) for the research plan and [paper/main.tex](paper/main.tex)
for the manuscript.

## Development

Enter `devenv shell` to get the project tools. Run the initial tests from the
project root.

```sh
{% if cookiecutter.language == 'python' %}
uv sync
uv run pytest
{% elif cookiecutter.language == 'r' %}
Rscript --vanilla tests/smoke.R
{% else %}
julia --startup-file=no --project=. -e 'using Pkg; Pkg.instantiate()'
julia --startup-file=no --project=. -e 'using Pkg; Pkg.test(; allow_reresolve=false)'
{% endif %}
```

Reusable code lives in `{{ cookiecutter.__source_path }}`. See
[AGENTS.md](AGENTS.md) for dependency management, validation, and the paper
build.

Record seeds, parameters, input provenance, and commands with each experiment.
Keep large datasets and generated outputs out of Git; document how to reproduce
them when they are introduced.

## Manuscript

Run `task paper` to build `build/main.pdf` with XeLaTeX. Add bibliography
entries to `paper/references.bib` and manuscript macros to `paper/macros.tex`.

Run `task arxiv` to build `build/arxiv.tar.gz` and preview it in
`build/arxiv.pdf`. Select XeLaTeX when submitting the archive.

Keep manuscript inputs in `paper/`. Figures in the project's `figures/`
directory can also be referenced as `../figures/` from the manuscript.
