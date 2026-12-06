import pytest

import version
from version import get_version


@pytest.fixture
def mock_package(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(version, "__version__", "1.2.3")


@pytest.mark.usefixtures("mock_package")
@pytest.mark.parametrize(
    ("tag", "expected"),
    [
        ("v1.2.4", "1.2.4"),  # a release
        ("v1.2.4-rc.2", "1.2.4-rc.2"),  # a PR's release candidate
        ("", "1.2.3"),  # no tag (a local build): the package version
    ],
)
def test_get_version_reports_the_image_tag(
    monkeypatch: pytest.MonkeyPatch, tag: str, expected: str
) -> None:
    monkeypatch.setenv("TAG_NAME", tag)
    monkeypatch.setenv("COMMIT_SHA", "abc123")
    assert get_version() == f"nomad-events-to-slack version: {expected} (abc123)"


@pytest.mark.usefixtures("mock_package")
def test_get_version_without_build_args(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TAG_NAME", raising=False)
    monkeypatch.delenv("COMMIT_SHA", raising=False)
    assert get_version() == "nomad-events-to-slack version: 1.2.3 (None)"
