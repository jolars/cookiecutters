#!/usr/bin/env python3
"""Check the research template with Cookiecutter and the Python standard library."""

import json
import os
import shutil
import stat
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path
from uuid import UUID

TEMPLATE = Path(__file__).resolve().parents[1]


class TemplateTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory(prefix="research-template-")
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)

    def render(self, template=TEMPLATE, **context):
        return subprocess.run(
            [
                "cookiecutter",
                "--no-input",
                "--default-config",
                "--output-dir",
                str(self.root),
                str(template),
                *(f"{key}={value}" for key, value in context.items()),
            ],
            check=False,
            capture_output=True,
            text=True,
            env={**os.environ, "HOME": str(self.root)},
        )

    def assert_no_rust(self, project):
        self.assertFalse((project / "Cargo.toml").exists())
        self.assertFalse((project / "rust").exists())
        self.assertFalse((project / "tests/test_kernels.py").exists())
        self.assertFalse(list(project.rglob("_native.pyi")))
        self.assertNotIn("languages.rust", (project / "devenv.nix").read_text())
        self.assertNotIn("rustup", (project / ".github/workflows/ci.yml").read_text())

    def assert_renovate(self, project, managers, manifests):
        config = json.loads((project / ".github/renovate.json").read_text())
        self.assertEqual(config["extends"], ["github>jolars/renovate-config"])
        self.assertCountEqual(config["enabledManagers"], ["github-actions", *managers])
        self.assertCountEqual(config["includePaths"], [".github/**", *manifests])
        for manifest in manifests:
            self.assertTrue((project / manifest).is_file())
        self.assertFalse((project / ".github/dependabot.yml").exists())

    def assert_research_scaffold(self, project):
        for filename in (
            "paper/main.tex",
            "paper/macros.tex",
            "paper/references.bib",
            "README.md",
            "TODO.md",
            "AGENTS.md",
            "devenv.nix",
            "devenv.yaml",
            "panache.toml",
            "Taskfile.yml",
            "scripts/package_arxiv.py",
            ".github/workflows/ci.yml",
        ):
            with self.subTest(filename=filename):
                self.assertTrue((project / filename).is_file())
        self.assertFalse((project / ".bootstrap-research-variants").exists())
        self.assertFalse((project / "versionary.jsonc").exists())
        self.assertFalse((project / ".github/workflows/release.yml").exists())

    def test_default_project(self):
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        project = self.root / "research-project"
        metadata = tomllib.loads((project / "pyproject.toml").read_text())
        self.assertEqual(metadata["project"]["name"], "research-project")
        self.assertEqual(metadata["project"]["requires-python"], ">=3.13")
        self.assertTrue(
            any(
                dep.startswith("pytest>=")
                for dep in metadata["dependency-groups"]["dev"]
            )
        )
        self.assertEqual(metadata["build-system"]["build-backend"], "maturin")
        self.assertEqual(
            metadata["tool"]["maturin"]["module-name"], "research_project._native"
        )
        cargo = tomllib.loads((project / "Cargo.toml").read_text())
        self.assertIn("pyo3", cargo["dependencies"])
        self.assertTrue((project / "rust/lib.rs").is_file())
        for source in project.rglob("*.py"):
            compile(source.read_text(), str(source), "exec")
        self.assert_research_scaffold(project)
        self.assert_renovate(
            project, ["cargo", "pep621"], ["Cargo.toml", "pyproject.toml"]
        )

    def test_python_only(self):
        result = self.render(use_rust="no")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        project = self.root / "research-project"
        metadata = tomllib.loads((project / "pyproject.toml").read_text())
        self.assertEqual(metadata["build-system"]["build-backend"], "hatchling.build")
        self.assertNotIn("maturin", metadata["tool"])
        self.assert_no_rust(project)
        self.assert_research_scaffold(project)
        self.assert_renovate(project, ["pep621"], ["pyproject.toml"])

    def test_r_project(self):
        result = self.render(language="r", use_rust="yes")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        project = self.root / "research-project"
        self.assertTrue((project / "R/methods.R").is_file())
        self.assertTrue((project / "tests/smoke.R").is_file())
        self.assertFalse((project / "src").exists())
        self.assertFalse((project / "pyproject.toml").exists())
        self.assertFalse((project / "Project.toml").exists())
        self.assert_no_rust(project)
        self.assert_research_scaffold(project)
        self.assert_renovate(project, [], [])

    def test_julia_project(self):
        result = self.render(language="julia", use_rust="yes")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        project = self.root / "research-project"
        metadata = tomllib.loads((project / "Project.toml").read_text())
        self.assertEqual(metadata["name"], "ResearchProject")
        self.assertEqual(UUID(metadata["uuid"]).version, 4)
        self.assertTrue((project / "src/ResearchProject.jl").is_file())
        self.assertTrue((project / "test/runtests.jl").is_file())
        self.assertFalse((project / "tests").exists())
        self.assertFalse((project / "pyproject.toml").exists())
        self.assertFalse((project / "R").exists())
        self.assert_no_rust(project)
        self.assert_research_scaffold(project)
        self.assert_renovate(project, ["julia"], ["Project.toml"])

    def test_read_only_template(self):
        template = self.root / "template"
        shutil.copytree(TEMPLATE, template)
        for path in template.rglob("*"):
            if path.is_file():
                path.chmod(stat.S_IRUSR)

        result = self.render(template, language="julia")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        project = self.root / "research-project"
        for filename in ("Project.toml", "README.md", "src/ResearchProject.jl"):
            with self.subTest(filename=filename):
                self.assertTrue((project / filename).stat().st_mode & stat.S_IWUSR)

    def test_custom_names_and_metadata(self):
        description = 'Compare "A" and "B" with C:\\data.\nRecord uncertainty.'
        result = self.render(
            project_name="Robust & Sparse_Models: 50% {Pilot}",
            project_slug="robust-sparse",
            module_name="sparse_methods",
            description=description,
            affiliation="Statistics & Data Science",
            research_question="When does p > n change the comparison?",
            python_version="3.14",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        project = self.root / "robust-sparse"
        metadata = tomllib.loads((project / "pyproject.toml").read_text())
        self.assertEqual(metadata["project"]["description"], description)
        self.assertEqual(metadata["project"]["requires-python"], ">=3.14")
        self.assertEqual(
            metadata["tool"]["maturin"]["module-name"], "sparse_methods._native"
        )
        self.assertTrue((project / "src/sparse_methods/__init__.py").is_file())
        paper = (project / "paper/main.tex").read_text()
        self.assertIn(r"Robust \& Sparse\_Models: 50\% \{Pilot\}", paper)
        self.assertIn(r"\affil{Statistics \& Data Science}", paper)
        self.assertIn("pkgs.python314", (project / "devenv.nix").read_text())

    def test_rejects_invalid_names(self):
        for context in (
            {"project_slug": "Bad Name"},
            {"module_name": "bad-name"},
            {"module_name": "class"},
            {"language": "julia", "module_name": "lowercase"},
            {"language": "julia", "module_name": "Test"},
        ):
            with self.subTest(context=context):
                result = self.render(**context)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse((self.root / "research-project").exists())


if __name__ == "__main__":
    unittest.main()
