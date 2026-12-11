# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with
code in this repository.

## What this is

A collection of [cookiecutter](https://cookiecutter.readthedocs.io/) templates
for scaffolding the author's own project types: Rust, Python, Julia, Python/C++
and R packages, reproducible research projects, and LaTeX articles, posters, and
presentations.

Each directory with a `cookiecutter.json` defines an independent template. See
`README.md` for the template inventory.

## Editing templates

- Template files live under the rendered directory whose name is a Jinja2
  expression, e.g. `python_package/{{cookiecutter.dir_name}}/pyproject.toml`.
  Quote these paths in the shell (the `{{ }}` braces are glob/brace-expansion
  bait).
- Check the rendered directory name in the template you're editing. Most use
  `{{cookiecutter.dir_name}}`. `tex-poster` uses `{{cookiecutter.slug}}`, and
  `research-project` uses `{{cookiecutter.project_slug}}`.
- File and directory names, not just file contents, are rendered—e.g.
  `{{cookiecutter.project_slug}}.tex`.
- Untracked leftover directories like `{{cookiecutter.slug}}/` or
  `{{cookiecutter.project_name}}/` exist inside some templates from past
  renames. They are git-ignored cruft; the live template is whatever
  `git ls-files` tracks. Edit only the tracked directory.
- `_copy_without_render` in each `cookiecutter.json` lists globs (PDFs, images,
  compiled objects, and often `.github/*` or `.github/workflows/*`) that are
  copied verbatim. Files matching these are NOT Jinja2-rendered, so cookiecutter
  variables inside them stay literal—keep that in mind when adding such files.
- `python_cpp_package` uses the `jinja2_time` extension to compute its `year`.
  Update hardcoded years when editing other templates that use a year.

## Testing a template

Validate templates by generating them into a temporary directory.

```fish
cd /tmp
cookiecutter --no-input /home/jola/.cookiecutters/<template_name>
```

`--no-input` uses the defaults from `cookiecutter.json`. For
`python_cpp_package` you also need `pip install jinja2-time` (or run it from an
environment that has it). After a change, regenerate and inspect the output dir
to confirm Jinja2 renders cleanly and filenames came out as expected.

The `python_cpp_package` CI goes further than generation: it installs the
generated package with `uv pip install -e .`, runs `pytest tests/ -v`, and
builds docs with `sphinx-build -M html docs/source docs/build`. The Rust test
runs formatting, Clippy, and Cargo tests. If you change either template, run
those checks against the generated project.

## CI

Each template has its own workflow in `.github/workflows/test-<template>.yml`,
path-filtered to that template's directory (plus a weekly schedule and manual
dispatch). A change to one template only triggers its own workflow—so verify the
generation locally for the template you touched rather than relying on CI to
cover siblings.

Run `python3 research-project/tests/test_template.py` from the repository root
to check the research variants. The suite renders into temporary directories.

## Conventions baked into the generated projects

These reflect the author's tooling and are worth preserving across templates for
consistency:

- `devenv` (`devenv.nix`/`devenv.yaml`) for environment setup and tasks. Run
  `devenv tasks list` to discover commands and `devenv tasks run project:test`
  to run a task. Python documentation previews use `devenv up docs`.
- `uv` for Python dependency/install management.
- Formatting config shipped per language: `air.toml` (R), `.latexindent.yaml`
  and `.texlabroot` (LaTeX), `ruff` (Python).
- Documentation via Sphinx (Python) or Documenter.jl (Julia).
- Panache for Markdown formatting and linting, Versionary for releases, and a
  concise `AGENTS.md` for package templates.
