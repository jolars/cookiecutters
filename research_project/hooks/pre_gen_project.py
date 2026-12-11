import keyword
import re
from os.path import lexists

project_slug = {{ cookiecutter.project_slug | tojson }}
language = {{ cookiecutter.language | tojson }}
module_name = {{ cookiecutter.module_name | tojson }}

if lexists(".bootstrap-research-variants"):
    raise SystemExit("The template needs an unused .bootstrap-research-variants directory.")

if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", project_slug):
    raise SystemExit(
        "project_slug must use lowercase letters, digits, and hyphens, starting with a letter."
    )

if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", module_name):
    raise SystemExit(
        "module_name must start with a letter and use letters, digits, or underscores."
    )

if language == "python" and (
    not module_name.islower() or keyword.iskeyword(module_name)
):
    raise SystemExit(
        "module_name must be a lowercase Python identifier that is not a keyword."
    )

if language == "julia" and (
    not module_name[0].isupper() or module_name in {"Base", "Core", "Main", "Pkg", "Test"}
):
    raise SystemExit(
        "Choose an uppercase-initial Julia module name distinct from Base, Core, Main, Pkg, and Test."
    )
