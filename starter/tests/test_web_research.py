"""Web research on the real web, with the guardrails enforced in code."""
import pytest

from app import web_research as web

QUERY = "Kandla Mundra port operations September 2026"


def test_saved_pages_become_soft_located_evidence_offline():
    found, refused = web.research(QUERY)
    assert len(found) == 2 and refused == []
    page = found[web.url_id("https://gujarat-ports-news.example/2026/10/kandla-mundra-september-volumes")]
    assert not page.hard and "[para 2] Gujarat Ports News" in page.content and "sha256" in page.content


@pytest.mark.parametrize("url", ["https://www.some-random-site.com/a", "http://rbi.org.in/press", "https://evil.example/x"])
def test_only_https_sites_on_the_allowlist_are_read(url):
    with pytest.raises(web.WebRefused, match="allowlist"):
        web.fetch(url)


def test_live_pages_behind_a_login_or_captcha_are_left_to_a_person(tmp_path, monkeypatch):
    monkeypatch.setattr(web, "WEB", tmp_path)
    (tmp_path / "allowlist.json").write_text('{"domains": ["rbi.org.in"]}', encoding="utf-8")
    monkeypatch.setenv("WEB_MODE", "live")
    monkeypatch.setattr(web, "_robots_ok", lambda url: True)
    monkeypatch.setattr(web, "_read_live", lambda url: "Please complete the CAPTCHA to continue.")
    with pytest.raises(web.WebRefused, match="captcha"):
        web.fetch("https://rbi.org.in/a")
    monkeypatch.setattr(web, "_robots_ok", lambda url: False)
    with pytest.raises(web.WebRefused, match="robots.txt"):
        web.fetch("https://rbi.org.in/b")


def test_a_live_page_is_read_once_and_saved_with_its_hash(tmp_path, monkeypatch):
    monkeypatch.setattr(web, "WEB", tmp_path)
    (tmp_path / "allowlist.json").write_text('{"domains": ["rbi.org.in"]}', encoding="utf-8")
    monkeypatch.setenv("WEB_MODE", "live")
    monkeypatch.setattr(web, "_robots_ok", lambda url: True)
    reads = []
    monkeypatch.setattr(web, "_read_live", lambda url: reads.append(url) or "Press release.\n\nRepo rate unchanged.")
    first = web.fetch("https://rbi.org.in/press/1")
    assert len(first["sha256"]) == 64 and web.fetch("https://rbi.org.in/press/1") == first and len(reads) == 1


def test_offline_mode_never_touches_the_network(monkeypatch):
    monkeypatch.setattr(web, "_read_live", lambda url: pytest.fail("no network expected"))
    with pytest.raises(web.WebRefused, match="offline"):
        web.fetch("https://rbi.org.in/never-saved")
