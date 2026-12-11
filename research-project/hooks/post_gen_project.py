import shutil
import stat
from pathlib import Path
from uuid import uuid4

language = {{ cookiecutter.language | tojson }}
with_rust = {{ cookiecutter.__with_rust | tojson }} == "yes"
variants = Path(".bootstrap-research-variants")

selected = ["common", language]
if with_rust:
    selected.append("python-rust")

for variant in selected:
    source_dir = variants / variant
    for source in source_dir.rglob("*"):
        if source.is_file():
            destination = source.relative_to(source_dir)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            # Cookiecutter preserves the read-only modes of Nix store templates.
            destination.chmod(destination.stat().st_mode | stat.S_IWUSR)

if language == "julia":
    julia_project = Path("Project.toml")
    metadata = julia_project.read_text(encoding="utf-8")
    julia_project.write_text(
        metadata.replace("00000000-0000-0000-0000-000000000000", str(uuid4()), 1),
        encoding="utf-8",
    )

shutil.rmtree(variants)
