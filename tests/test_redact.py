import logging

import pytest

import app
from app import post_message_to_slack, redact_hook_url

HOOK_URL = "https://hooks.slack.com/services/T000/B000/secrettoken"


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        (HOOK_URL, "https://hooks.slack.com/<redacted>"),
        ("", "<no webhook>"),
        ("not a url", "<no webhook>"),
    ],
)
def test_redact_hook_url(url: str, expected: str) -> None:
    assert redact_hook_url(url) == expected


class _FakeConnection:
    def __init__(self, host: str) -> None:
        self.host = host

    def request(self, *_args: object) -> None:
        pass

    def getresponse(self) -> "_FakeConnection":
        return self

    def read(self) -> bytes:
        return b"ok"


def test_debug_log_does_not_contain_the_webhook(
    caplog: pytest.LogCaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(app.http.client, "HTTPSConnection", _FakeConnection)
    caplog.set_level(logging.DEBUG)
    assert post_message_to_slack(HOOK_URL, "{}") is True
    assert "secrettoken" not in caplog.text
    assert "https://hooks.slack.com/<redacted>" in caplog.text
