{ pkgs, ... }:

{
  packages = [
    pkgs.go-task
    pkgs.badness
    pkgs.panache
{% if cookiecutter.language == 'python' %}
    pkgs.ruff
{% elif cookiecutter.language == 'r' %}
    pkgs.python3
    pkgs.arity
{% else %}
    pkgs.python3
    pkgs.fatou
{% endif %}
    (pkgs.texlive.combine {
      inherit (pkgs.texlive)
        scheme-small
        collection-xetex
        latexmk
        abstract
        algorithmicx
        algorithms
        biber
        biblatex
        cleveref
        csquotes
        fontsetup
        newcomputermodern
        preprint
        unicode-math
        xurl
        ;
    })
  ];

{% if cookiecutter.language == 'python' %}
  languages.python = {
    enable = true;
    package = pkgs.python{{ cookiecutter.python_version | replace('.', '') }};
    venv.enable = true;
    uv = {
      enable = true;
      sync.enable = true;
    };
  };
{% if cookiecutter.__with_rust == 'yes' %}
  languages.rust.enable = true;
{% endif %}
{% elif cookiecutter.language == 'r' %}
  languages.r = {
    enable = true;
    lsp.enable = false;
  };
{% else %}
  languages.julia.enable = true;
{% endif %}

  git-hooks.hooks = {
{% if cookiecutter.language == 'python' %}
    ruff.enable = true;
    ruff-format.enable = true;
{% if cookiecutter.__with_rust == 'yes' %}
    rustfmt.enable = true;
{% endif %}
{% elif cookiecutter.language == 'r' %}
    arity = {
      enable = true;
      entry = "arity format --check --force-exclude";
      files = "(^|/)(DESCRIPTION|[^/]*\\.[rR])$";
      language = "system";
    };
{% else %}
    fatou = {
      enable = true;
      entry = "fatou format --check --force-exclude";
      files = "\\.jl$";
      language = "system";
    };
{% endif %}
    badness = {
      enable = true;
      entry = "badness format --check --force-exclude";
      files = "\\.(tex|sty|cls|dtx|ins|bib)$";
      language = "system";
    };
    panache = {
      enable = true;
      entry = "panache format --force-exclude";
      files = "\\.(md|markdown|qmd|[rR]md|[rR]markdown)$";
      language = "system";
    };
  };
}
