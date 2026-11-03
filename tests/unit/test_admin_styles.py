"""The admin shell's styles belong to Feather, and its icons have a size.

The admin templates are scaffolded into a project, and their styles used to be
scaffolded into app.css, which the project then owns. Customise or regenerate
app.css and the markup kept a class nothing defined. That failed silently and
badly: an <svg> with a viewBox and no size renders at its natural size, so the
sidebar's feather filled the page.
"""

import re
from pathlib import Path

import pytest

import feather
from feather.scaffold import render_project

pytestmark = pytest.mark.unit

PACKAGE = Path(feather.__file__).resolve().parent
ADMIN_CSS = PACKAGE / "templates" / "styles" / "admin.css"
AUTH_APP = dict(
    name="admin_app",
    database="postgresql",
    db_url="postgresql://localhost/admin_app",
    include_auth=True,
    tenant_mode="single",
    admin_email="admin@example.com",
)


def test_feather_ships_the_admin_styles():
    css = ADMIN_CSS.read_text()
    for selector in (".app-shell", ".sidebar-logo-icon", ".admin-card", ".admin-content .bg-white"):
        assert selector in css


def test_a_scaffolded_app_css_imports_them_instead_of_copying_them():
    css = render_project(AUTH_APP)["static/css/app.css"]
    assert '@import "../../.feather-templates/styles/admin.css";' in css
    assert css.index("styles/admin.css") > css.index('@import "./ui.css"'), "tokens first, then the rules using them"
    assert ".sidebar-logo-icon" not in css and ".admin-card" not in css


def test_every_svg_has_a_size_without_css():
    """A missing rule leaves an icon slightly wrong, not the size of the page."""
    files = render_project(AUTH_APP)
    sources = {path: body for path, body in files.items() if path.endswith(".html")}
    for path in (PACKAGE / "templates").rglob("*.html"):
        sources[str(path.relative_to(PACKAGE))] = path.read_text()
    unsized = [
        f"{path}: {tag[:60]}"
        for path, body in sources.items()
        for tag in re.findall(r"<svg\b[^>]*>", body)
        if not (re.search(r'\swidth="', tag) and re.search(r'\sheight="', tag))
    ]
    assert not unsized, "\n".join(unsized)
    assert any("sidebar-logo-icon" in body for body in sources.values()), "the admin logo was not rendered"


def test_backdrops_dim_the_page_in_dark_mode_too():
    """The ink is near-white in dark mode, so a scrim made of it lightens the page."""
    files = render_project(dict(AUTH_APP, tenant_mode="multi"))
    sources = [ADMIN_CSS.read_text()] + [body for path, body in files.items() if "admin" in path]
    assert not any(re.search(r"bg-ink/\d", body) for body in sources)
    assert re.search(r"\.mobile-drawer-backdrop \{\s*@apply[^;]*bg-black/", sources[0])
    assert re.search(r"\.confirm-modal-backdrop \{\s*@apply[^;]*bg-black/", sources[0])


def test_a_switch_that_is_on_has_a_knob_that_shows_on_the_accent():
    """In dark mode the accent is near-white: a white knob vanished into it."""
    assert re.search(r"\.peer:checked ~ \.admin-toggle-knob \{\s*@apply bg-accent-ink;", ADMIN_CSS.read_text())
