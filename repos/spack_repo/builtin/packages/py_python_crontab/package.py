# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonCrontab(PythonPackage):
    """Python API for reading and writing user and system crontab files,
    with parsing and validation of cron time specifications."""

    homepage = "https://gitlab.com/doctormo/python-crontab/"
    pypi = "python-crontab/python_crontab-3.3.0.tar.gz"

    maintainers("JoshuaSBrown")

    license("LGPL-3.0-or-later")

    version("3.3.0", sha256="007c8aee68dddf3e04ec4dce0fac124b93bd68be7470fc95d2a9617a15de291b")

    depends_on("py-setuptools", type="build")

    # Optional feature, off by default to match the PyPI install.
    variant("schedule", default=False, description="Enable cron schedule iteration (croniter)")

    depends_on("py-croniter", type=("build", "run"), when="+schedule")
