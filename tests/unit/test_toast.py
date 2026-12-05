"""Toasts stack: two at once sit one above another, never on top of each
other (an app showed "added" and "Connected" overlapping, 2026-12-05)."""

import re
from pathlib import Path

import feather

ROOT = Path(feather.__file__).parent
SCAFFOLD = ROOT / "scaffold"


def _rule(css: str, selector: str) -> str:
    match = re.search(re.escape(selector) + r"\s*\{([^}]*)\}", css)
    assert match, f"no {selector} rule"
    return match.group(1)


def test_the_container_stacks_and_a_toast_is_never_fixed_on_its_own():
    css = (ROOT / "templates/components/toast.html").read_text()
    container = _rule(css, "#toast-container")
    assert "position: fixed" in container and "flex-direction: column" in container
    assert "position" not in _rule(css, "\n.toast"), "a fixed toast overlaps the next"


def test_toast_js_fades_with_a_class_not_inline_styles():
    js = (ROOT / "static/toast.js").read_text()
    assert ".style." not in js and "is-leaving" in js


def test_an_admin_page_has_one_container_and_shows_a_redirects_toast_once():
    for kind in ("auth", "multi_tenant"):
        page = (SCAFFOLD / kind / "templates/pages/admin/base.html.tmpl").read_text()
        assert 'id="toast-container"' not in page, "base.html renders it"
        assert "pending-toast-data" not in page, "base.html renders it"
    admin_js = (SCAFFOLD / "auth/static/js/admin.js.tmpl").read_text()
    assert "pending-toast-data" not in admin_js, "toast.js shows it"
