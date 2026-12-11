# Project Guidance

## Research Question

{{ cookiecutter.research_question }}

Reusable methods live in `{{ cookiecutter.__source_path }}`, and the manuscript
is in `paper/main.tex`. `TODO.md` tracks the investigation.

Enter `devenv shell` and retain `devenv.lock`.
{% if cookiecutter.language == 'python' %}
Use `uv sync` for the first install, `uv add` for dependencies, and
`uv add --dev` for development tools. Retain `uv.lock`. When changing Python
versions, keep `.python-version`, `requires-python` in `pyproject.toml`, and
the devenv interpreter consistent. On NixOS use the Python and Ruff executables
provided by devenv.
{% if cookiecutter.__with_rust == 'yes' %}
Retain `Cargo.lock` and check native kernels against the Python reference.
{% endif %}
{% elif cookiecutter.language == 'r' %}
Add R packages through `languages.r.package` in `devenv.nix` by passing
`pkgs.rPackages` entries to `pkgs.rWrapper.override`. Add the same R
dependencies to the CI setup when the tests need them.
{% else %}
Run `Pkg.instantiate()` before testing a fresh checkout. Use `Pkg.add` in the
project environment for dependencies. Retain `Manifest.toml` with
`Project.toml`.
{% endif %}

## Validation

```sh
{% if cookiecutter.language == 'python' %}
uv sync --locked
uv run pytest
{% if cookiecutter.__with_rust == 'yes' %}
cargo fmt --all -- --check
cargo clippy --locked --all-targets -- -D warnings
{% endif %}
ruff check .
ruff format --check .
uv build
{% elif cookiecutter.language == 'r' %}
Rscript --vanilla tests/smoke.R
arity format --check .
{% else %}
julia --startup-file=no --project=. -e 'using Pkg; Pkg.instantiate()'
julia --startup-file=no --project=. -e 'using Pkg; Pkg.test(; allow_reresolve=false)'
fatou format --check .
{% endif %}
panache format --check .
panache lint .
badness format --check .
latexmk -cd -pdf -interaction=nonstopmode -halt-on-error paper/main.tex
```

{% if cookiecutter.language == 'julia' %}
Tests live in `test/`.
{% else %}
Tests live in `tests/`.
{% endif %}
Add method tests as the investigation develops.
Record experiment commands, seeds, parameters, and data provenance. Keep
generated data and paper build artifacts out of Git. Distinguish hypotheses from
verified findings in the manuscript and research plan.
