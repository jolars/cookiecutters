# Cookiecutters :cookie:

This repository contains a collection of
[cookiecutter](https://cookiecutter.readthedocs.io/en/latest/) templates for
quickly scaffolding various types of projects. Each template is designed to help
you get started with best practices and standard structures for different kinds
of applications and libraries.

## Start a project

Clone this repository into Cookiecutter's default template directory once per
machine.

```sh
git clone https://github.com/jolars/cookiecutters.git ~/.cookiecutters
```

Run the commands below from the directory where you want the new project.

  | Project                                             | Command                                                      |
  | ---                                                 | ---                                                          |
  | Python package                                      | `cookiecutter python-package`                                |
  | Python package with C++                             | `cookiecutter python-cpp-package`                            |
  | Rust package                                        | `cookiecutter rust-package`                                  |
  | Julia package                                       | `cookiecutter julia-package`                                 |
  | R package                                           | `cookiecutter r-package`                                     |
  | R, Python, or Julia investigation with a manuscript | `cookiecutter research-project`                              |
  | Reproducible project with an embedded R package     | `cookiecutter r-project`                                     |
  | Standalone LaTeX article                            | `cookiecutter tex-article`                                   |
  | Slides or poster                                    | `cookiecutter tex-presentation` or `cookiecutter tex-poster` |

The commands prompt for project details. `cookiecutter --list-installed` lists
available templates. On Johan's NixOS machines, `cc` is an alias for
`cookiecutter`, and the `bootstrap-project` and `bootstrap-research` Codex
skills use the same checkout. Pull template updates there with
`git -C ~/.cookiecutters pull --ff-only`.

Package templates share a baseline built around devenv, GitHub Actions,
Renovate, Versionary, and `AGENTS.md`. The research template includes a
LaTeX manuscript, a research plan, and optional Rust bindings for Python. Follow
the generated `AGENTS.md` or README for the project's setup and checks.

Every generated project has a `Taskfile.yml`. Enter `devenv shell` and run
`task --list` to see the available commands. For research projects, run
`task paper` to build the manuscript or `task arxiv` to build and verify
`build/arxiv.tar.gz` and generate a preview at `build/arxiv.pdf`.

The **Update devenv lockfile** workflow runs on the first of each month at
04:23 UTC. It opens or updates a pull request when `devenv update` changes
`devenv.lock`. Enable **Allow GitHub Actions to create and approve pull
requests** under the repository's **Settings → Actions → General → Workflow
permissions**. You can also run the workflow manually from the Actions tab.

All templates use Panache for Markdown. Julia projects use Fatou and R
projects use Arity to format source code.

The standalone LaTeX templates and `r-project` use Badness to format LaTeX
and BibTeX. After initializing Git, enter `devenv shell` to install the
pre-commit hook. Run `badness format .` to format the whole project. If the
hook reformats staged files, stage the changes and commit again.

For a pure Python investigation, choose `no` at the Rust bindings prompt. In
scripts, pass `language=python use_rust=no`. Use `language=r` or
`language=julia` for the other backends.

Package templates and the R research-project template define development
commands as [devenv tasks](https://devenv.sh/tasks/) in `devenv.nix`. Run
`devenv tasks list` to see the available commands, then run a task with
`devenv tasks run project:test`, for example. Python templates also provide a
documentation preview [process](https://devenv.sh/processes/), started with
`devenv up docs`.
