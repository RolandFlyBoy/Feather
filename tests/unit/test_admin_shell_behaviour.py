"""What the scaffolded admin does, found by running it.

Three things a browser showed and the tests didn't: `feather dev --no-vite`
served pages wired to a dev server that wasn't running; a status switch
suspended a user or a tenant without asking; and toggling a tenant left the
status badge on the same page showing the old state.
"""

import pytest
from flask import Flask, render_template_string

from feather.core.helpers import setup_template_helpers
from feather.scaffold import render_project

pytestmark = pytest.mark.unit

MULTI_TENANT = dict(
    name="tenant_app",
    database="postgresql",
    db_url="postgresql://localhost/tenant_app",
    include_auth=True,
    tenant_mode="multi",
    admin_email="admin@example.com",
)


@pytest.fixture(scope="module")
def files():
    return render_project(MULTI_TENANT)


def _feather_vite(monkeypatch, debug, **env):
    for key in ("FEATHER_NO_VITE", "FEATHER_VITE"):
        monkeypatch.delenv(key, raising=False)
    for key, value in env.items():
        monkeypatch.setenv(key, value)
    app = Flask(__name__)
    app.debug = debug
    setup_template_helpers(app)
    with app.test_request_context("/"):
        return render_template_string("{{ feather_vite }}")


def test_feather_vite_is_on_in_debug_unless_vite_is_turned_off(monkeypatch):
    assert _feather_vite(monkeypatch, debug=True) == "True"
    assert _feather_vite(monkeypatch, debug=True, FEATHER_NO_VITE="1") == "False"
    assert _feather_vite(monkeypatch, debug=True, FEATHER_VITE="0") == "False"
    assert _feather_vite(monkeypatch, debug=False) == "False"


def test_no_template_picks_the_dev_server_on_debug_alone(files):
    """config.DEBUG is true under --no-vite too, where no dev server runs."""
    for path, body in files.items():
        if path.endswith(".html") and "localhost:5173" in body:
            assert "{% if config.DEBUG %}" not in body, path
            assert "{% if feather_vite %}" in body, path


def test_suspending_a_user_or_a_tenant_asks_first(files):
    for path in ("templates/partials/admin/user_actions.html", "templates/partials/admin/tenant_actions.html"):
        assert "hx-confirm=" in files[path] and "Suspend" in files[path], path


def test_a_cancelled_question_flips_the_switch_back(files):
    """A checkbox has changed by the time it asks; a cancel must undo that."""
    app_js = files["static/js/app.js"]
    assert "asker = e.detail.elt" in app_js
    assert 'asker.type === "checkbox"' in app_js and "asker.checked = !asker.checked" in app_js


def test_toggling_a_tenant_updates_its_status_badge_too(files):
    badge = files["templates/partials/admin/tenant_status_badge.html"]
    assert 'id="tenant-status-badge"' in badge and 'hx-swap-oob="true"' in badge
    assert 'include "partials/admin/tenant_status_badge.html"' in files["templates/pages/admin/tenant_detail.html"]
    assert 'tenant_status_badge.html", tenant=tenant, oob=True' in files["routes/pages/admin.py"]
