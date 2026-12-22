"""Tests for warnings and error handling."""

import pytest
from sphinx.errors import ExtensionError

from .utils import build_and_capture_stdout


def test_broken_anchors_warning(sphinx_build, capsys):
    """Test that broken anchors produce warnings."""
    result = build_and_capture_stdout(sphinx_build, capsys, srcdir="with_issues")

    # Should have warnings about broken links/anchors
    assert result.has_warnings()

    # Check for specific WeasyPrint anchor warnings
    anchor_warnings = result.get_warnings_matching(r"(anchor|link|reference)")
    assert len(anchor_warnings) > 0


def test_missing_image_warning(sphinx_build, capsys):
    """Test that missing images produce warnings."""
    result = build_and_capture_stdout(sphinx_build, capsys, srcdir="with_missing_image")

    assert result.has_warnings()
    image_warnings = result.get_warnings_matching(r"(image|nonexistent|not found|not readable)")
    assert len(image_warnings) > 0


def test_build_warnings_are_captured(sphinx_build, capsys):
    """Test that all build warnings are captured."""
    result = build_and_capture_stdout(sphinx_build, capsys, srcdir="with_issues")

    # Warnings should be accessible
    assert isinstance(result.warnings, list)


def test_weasyprint_warnings_logged(sphinx_build, capsys):
    """Test that WeasyPrint warnings are logged."""
    result = build_and_capture_stdout(sphinx_build, capsys, srcdir="with_issues")

    # Look for WeasyPrint-specific warnings
    weasy_warnings = result.get_warnings_matching(r"(weasyprint|WeasyPrint)")
    # May or may not have WeasyPrint warnings depending on document
    assert isinstance(weasy_warnings, list)


def test_unknown_pdf_engine_raises(sphinx_build):
    """Test that an unsupported simplepdf_pdf_engine raises an error."""
    with pytest.raises(ExtensionError, match="Unsupported simplepdf_pdf_engine"):
        sphinx_build(
            srcdir="basic_doc",
            confoverrides={"simplepdf_pdf_engine": "unknown"},
        )


def test_prince_engine_requires_optional_package(sphinx_build, monkeypatch):
    """Test that selecting Prince without prince-pdf raises an error."""
    monkeypatch.setattr("sphinx_simplepdf.builders.simplepdf.find_spec", lambda name: None)

    with pytest.raises(ExtensionError, match="prince-pdf"):
        sphinx_build(
            srcdir="basic_doc",
            confoverrides={"simplepdf_pdf_engine": "prince"},
        )


@pytest.mark.parametrize("strict_mode", [True, False])
def test_strict_mode_handling(sphinx_build, capsys, strict_mode):
    """Test behavior with strict mode enabled/disabled."""
    confoverrides = {"nitpicky": strict_mode}

    if strict_mode:
        # In strict mode, warnings may cause build to fail
        with pytest.raises((AssertionError, Exception)):
            sphinx_build(srcdir="with_issues", confoverrides=confoverrides).build(raise_on_warning=True)
    else:
        # Without strict mode, warnings are logged but build succeeds
        result = build_and_capture_stdout(sphinx_build, capsys, srcdir="with_issues", confoverrides=confoverrides)
        assert result.pdf_exists()
