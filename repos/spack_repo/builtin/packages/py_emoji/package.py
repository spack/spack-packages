# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEmoji(PythonPackage):
    """Emoji for Python."""

    homepage = "https://github.com/carpedm20/emoji/"
    pypi = "emoji/emoji-1.5.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("2.16.0", sha256="ff9e9b1c48389ef78ed1787e7693c555e84e6bb9bac16be1fd65e1616dbf80c8")
    version("1.5.0", sha256="2eddd062f940924fb25a3108d84d77dc571927d91a419b4c30f37e253c791b19")

    depends_on("python@3.7:", when="@2.12:", type=("build", "run"))
    depends_on("python@3.8:", when="@2.15:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@65:", when="@2.12:", type="build")
