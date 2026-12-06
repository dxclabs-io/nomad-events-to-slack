import os

__title__ = "nomad-events-to-slack"
__version__ = "0.8.7"


def app_version() -> str:
    """The running build's version.

    Every deployed image is built from a tag (vX.Y.Z, or a PR's vX.Y.Z-rc.N), which the
    Dockerfile sets as TAG_NAME. A build without one (local runs) reports the package
    version.
    """
    tag = os.getenv("TAG_NAME") or ""
    return tag.removeprefix("v") or __version__


def get_version() -> str:
    return f"{__title__} version: {app_version()} ({os.getenv('COMMIT_SHA') or None})"
