"""Build and verify a source archive for arXiv from paper/main.tex."""

import os
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path

LATEXMK = [
    "latexmk",
    "-xelatex",
    "-recorder",
    "-interaction=nonstopmode",
    "-halt-on-error",
    "-file-line-error",
    "-Werror",
]


def recorded_inputs(directory, recorder):
    records = recorder.read_text(encoding="utf-8").splitlines()
    for record in records:
        if record.startswith("INPUT "):
            yield (directory / record.removeprefix("INPUT ")).resolve()


def submission_files(paper, compiled):
    """Map archive paths to inputs reported by the successful build."""
    files = {Path("main.tex"): paper / "main.tex"}
    references = paper / "references.bib"
    if references.is_file():
        files[Path("references.bib")] = references
    figures = paper.parent / "figures"
    for source in recorded_inputs(paper, compiled / "main.fls"):
        if source.is_relative_to(compiled):
            if source.suffix not in {".bbl", ".ind", ".gls", ".nls"}:
                continue
            target = source.relative_to(compiled)
        elif source.is_relative_to(paper):
            target = source.relative_to(paper)
        elif source.is_relative_to(figures):
            target = Path("figures") / source.relative_to(figures)
        else:
            continue
        if files.setdefault(target, source) != source:
            raise ValueError(f"Different manuscript inputs map to {target}")
    return files


def main():
    paper = Path("paper").resolve()
    build = Path("build").resolve()
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".arxiv-", dir=build) as temp:
        workspace = Path(temp)
        compiled = workspace / "compiled"
        compiled.mkdir()
        subprocess.run(
            [*LATEXMK, f"-outdir={compiled}", "main.tex"], cwd=paper, check=True
        )
        files = submission_files(paper, compiled)
        sources = workspace / "sources"
        for target, source in files.items():
            destination = sources / target
            destination.parent.mkdir(parents=True, exist_ok=True)
            if source.suffix in {".tex", ".sty", ".cls"}:
                content = source.read_text(encoding="utf-8")
                destination.write_text(
                    content.replace("../figures/", "figures/"), encoding="utf-8"
                )
            else:
                shutil.copyfile(source, destination)

        # Verify the archive can build using its included bibliography and inputs.
        environment = os.environ.copy()
        for variable in ("TEXINPUTS", "BIBINPUTS", "BSTINPUTS"):
            environment.pop(variable, None)
        environment["TEXMFHOME"] = str(workspace / "empty-texmf")
        subprocess.run(
            [*LATEXMK, "-norc", "-bibtex-", "main.tex"],
            cwd=sources,
            env=environment,
            check=True,
        )
        for source in recorded_inputs(sources, sources / "main.fls"):
            if source.is_relative_to(paper.parent) and not source.is_relative_to(
                sources
            ):
                raise ValueError(
                    f"Staged build used an input outside the bundle: {source}"
                )

        archive_path = workspace / "arxiv.tar.gz"
        with tarfile.open(archive_path, "w:gz") as archive:
            for target in sorted(files):
                archive.add(sources / target, arcname=target.as_posix())
        (sources / "main.pdf").replace(build / "arxiv.pdf")
        archive_path.replace(build / "arxiv.tar.gz")
    print("Created build/arxiv.tar.gz and build/arxiv.pdf")


if __name__ == "__main__":
    main()
