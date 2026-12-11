# ReproducibleRProject

<!-- badges: start -->
<!-- badges: end -->

A template for a reproducible research project using Singularity, R, and C++,
with package dependency management in R based on renv.

## Development

Enter the development environment and run the project tasks:

```console
devenv shell
devenv tasks run project:install
devenv tasks run project:test
```

Run `devenv tasks list` to see all available tasks.

## Manuscript

Run `task paper` to build `build/main.pdf` from `paper/main.tex`. Run
`task arxiv` to build `build/arxiv.tar.gz` and preview it in `build/arxiv.pdf`.
Keep manuscript inputs in `paper/`. Figures in the project's `figures/`
directory can also be referenced as `../figures/` from the manuscript.
