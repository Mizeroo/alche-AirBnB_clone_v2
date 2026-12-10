#!/usr/bin/python3
"""Package and deploy the web_static website to both web servers."""

import imp
import os

project_dir = os.path.dirname(os.path.abspath(__file__))

pack_module = imp.load_source(
    "pack_web_static",
    os.path.join(project_dir, "1-pack_web_static.py"))
deploy_module = imp.load_source(
    "deploy_web_static",
    os.path.join(project_dir, "2-do_deploy_web_static.py"))

do_pack = pack_module.do_pack
do_deploy = deploy_module.do_deploy


def deploy():
    """Create a web_static archive and deploy it to both web servers."""
    archive_path = do_pack()
    if not archive_path:
        return False

    return do_deploy(archive_path)
