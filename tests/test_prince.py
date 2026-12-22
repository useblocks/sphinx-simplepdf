"""Tests for the Prince PDF backend."""

import fitz
import pytest

from .utils import build_and_capture_stdout, extract_pdf_text

pytest.importorskip("prince_pdf")


def test_prince_build_succeeds(sphinx_build, capsys):
    """Test that a basic document builds successfully with Prince."""
    result = build_and_capture_stdout(
        sphinx_build,
        capsys,
        srcdir="basic_doc",
        confoverrides={"simplepdf_pdf_engine": "prince"},
    )

    assert result.pdf_exists()
    assert not result.has_warnings("ERROR:")
    assert "Basic Test Document" in extract_pdf_text(result.pdf_path())


def test_prince_flags_build_succeeds(sphinx_build, capsys):
    """Test that simplepdf_prince_flags are accepted."""
    result = build_and_capture_stdout(
        sphinx_build,
        capsys,
        srcdir="basic_doc",
        confoverrides={
            "simplepdf_pdf_engine": "prince",
            "simplepdf_prince_flags": ["--verbose"],
        },
    )

    assert result.pdf_exists()


def test_prince_pdf_metadata(sphinx_build, capsys):
    """Test that Prince writes configured PDF metadata."""
    result = build_and_capture_stdout(
        sphinx_build,
        capsys,
        srcdir="basic_doc",
        confoverrides={
            "simplepdf_pdf_engine": "prince",
            "author": "Test Author",
            "html_context": {
                "description": "A short description of this document.",
                "keywords": "sphinx, pdf, documentation",
            },
        },
    )

    with fitz.open(str(result.pdf_path())) as doc:
        metadata = doc.metadata

    assert metadata["title"] == "BasicTest documentation"
    assert metadata["author"] == "Test Author"
    assert metadata["subject"] == "A short description of this document."
    assert metadata["keywords"] == "sphinx, pdf, documentation"
    assert metadata["creator"].startswith("sphinx-simplepdf")
    assert metadata["producer"].startswith("Prince")
    assert metadata["creationDate"]
    assert metadata["modDate"]
