#!/usr/bin/python3
"""Distribute a web_static archive to both web servers."""

from fabric.api import env, put, run, settings
import os

env.hosts = ['44.201.176.129', '23.23.35.159']
env.user = 'ubuntu'


def do_deploy(archive_path):
    """Upload, extract, and activate a web_static release on each server."""
    if not archive_path or not os.path.isfile(archive_path):
        return False

    archive_name = os.path.basename(archive_path)
    if not archive_name.endswith(".tgz"):
        return False

    release_name = archive_name[:-4]
    remote_archive = "/tmp/{}".format(archive_name)
    release_path = "/data/web_static/releases/{}".format(release_name)
    current_link = "/data/web_static/current"

    try:
        with settings(warn_only=True):
            put(archive_path, remote_archive)

            result = run("mkdir -p {}".format(release_path))
            if not result.succeeded:
                return False

            result = run(
                "tar -xzf {} --strip-components=1 -C {}".format(
                    remote_archive, release_path))
            if not result.succeeded:
                return False

            result = run("rm -f {}".format(remote_archive))
            if not result.succeeded:
                return False

            result = run("rm -rf {}".format(current_link))
            if not result.succeeded:
                return False

            result = run("ln -s {} {}".format(release_path, current_link))
            if not result.succeeded:
                return False

        print("New version deployed!")
        return True
    except Exception:
        return False
