from agent_reach.utils.text import scrub_url_credentials


def test_diagnostics_still_redact_accidental_url_secrets():
    raw = "https://user:pass@example.test/?access_token=secret&page=2"
    scrubbed = scrub_url_credentials(raw)
    assert "user:pass" not in scrubbed
    assert "secret" not in scrubbed
    assert "page=2" in scrubbed
