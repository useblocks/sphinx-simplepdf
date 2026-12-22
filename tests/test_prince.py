"""Tests for the Prince PDF backend."""

import pytest

from .utils import build_and_capture_stdout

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
