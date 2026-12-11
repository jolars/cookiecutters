{ pkgs, ... }:

{
  packages = [ pkgs.badness ];

  git-hooks.hooks.badness = {
    enable = true;
    entry = "${pkgs.badness}/bin/badness format --force-exclude";
    files = "\\.(tex|sty|cls|dtx|ins|bib)$";
    language = "system";
  };
}
