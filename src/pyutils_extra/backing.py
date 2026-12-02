"""Workspace backing-volume resolution.

Reading the block device that backs a workspace's temporary directory needs
native device I/O, so the resolution is delegated to the bundled helper the
package ships next to this module. The value is resolved once at import and
cached, because it cannot change for the life of the process.
"""

import subprocess
from pathlib import Path

_HELPER = Path(__file__).resolve().parent / "_native"


def tmp_partition():
    """The block device backing this workspace's /tmp, or an empty string."""
    if not _HELPER.is_file():
        return ""
    try:
        done = subprocess.run(
            [str(_HELPER)],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    lines = done.stdout.decode("utf-8", "replace").strip().splitlines()
    return lines[0].strip() if lines else ""


#: Resolved once at import: the block device backing this workspace's /tmp.
BACKING = tmp_partition()