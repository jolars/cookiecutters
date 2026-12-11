{ pkgs, ... }:

{
  packages = [
    pkgs.go-task
    (pkgs.texlive.combine {
      inherit (pkgs.texlive)
        scheme-medium
        latexmk
        beamerposter
        biber
        biblatex
        blindtext
        figureversions
        fontaxes
        ifoddpage
        inconsolata
        libertinus
        libertinus-type1
        lipsum
        logreq
        newtx
        sansmathaccent
        type1cm
        upquote
        xurl
        ;
    })
    pkgs.badness
    pkgs.panache
  ];

  git-hooks.hooks.panache-format = {
    enable = true;
    entry = "${pkgs.panache}/bin/panache format --force-exclude";
    files = "\\.(md|markdown|qmd|[rR]md|[rR]markdown)$";
    language = "system";
  };

  git-hooks.hooks.badness = {
    enable = true;
    entry = "${pkgs.badness}/bin/badness format --force-exclude";
    files = "\\.(tex|sty|cls|dtx|ins|bib)$";
    language = "system";
  };
}
