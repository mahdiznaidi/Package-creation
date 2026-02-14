"""Sphinx configuration file."""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.abspath("../src"))

project = "package_creation_tutorial"
copyright = "2026, Mehdi"
author = "Mehdi"
release = "0.1.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
    "sphinx.ext.napoleon",
    "sphinx.ext.githubpages",
]

templates_path = ["_templates"]
exclude_patterns: list[str] = []
language = "en"

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
