#!/usr/bin/python3
"""Create a compressed archive of the web_static directory."""

from fabric.api import local
from datetime import datetime
import os


def do_pack():
    """Compress the web_static directory into a timestamped archive."""
    if not os.path.isdir("web_static"):
        return None

    if not os.path.exists("versions"):
        os.makedirs("versions")

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    archive_path = "versions/web_static_{}.tgz".format(timestamp)

    print("Packing web_static to {}".format(archive_path))
    result = local("tar -czvf {} web_static".format(archive_path))

    if result.succeeded and os.path.isfile(archive_path):
        size = os.path.getsize(archive_path)
        print("web_static packed: {} -> {}Bytes".format(
            archive_path, size))
        return archive_path

    return None
